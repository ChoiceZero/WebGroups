"""Work out the next version and the release notes for a release or prerelease.

Stable releases are tagged vX.Y.Z and start at v0.0.1; each one bumps Z.
Prereleases are tagged vX.Y.Z.N, where X.Y.Z is the latest stable release
(0.0.0 before the first one) and N counts up from 1 after each stable release.

Release notes list the pull requests merged since the previous tag of the
same kind: the last stable release for a release, the last prerelease for a
prerelease.

Usage: plan_release.py release|prerelease NOTES_FILE [VERSION]
Prints key=value lines (version, tag, previous_tag) for GITHUB_OUTPUT.
"""
import json
import os
import re
import subprocess
import sys

STABLE = re.compile(r'^v(\d+)\.(\d+)\.(\d+)$')
PRE = re.compile(r'^v(\d+)\.(\d+)\.(\d+)\.(\d+)$')


def run(*args):
    return subprocess.run(args, check=True, capture_output=True, text=True).stdout


def versions(pattern):
    found = []
    for tag in run('git', 'tag', '--list', 'v*').split():
        match = pattern.match(tag)
        if match:
            found.append((tuple(int(part) for part in match.groups()), tag))
    return sorted(found)


def text(version):
    return '.'.join(str(part) for part in version)


def next_version(kind, requested):
    stable = versions(STABLE)
    last_stable = stable[-1][0] if stable else (0, 0, 0)
    if kind == 'release':
        if requested:
            if not re.fullmatch(r'\d+\.\d+\.\d+', requested):
                sys.exit(f'Version "{requested}" must look like x.x.y, for example 0.1.0.')
            version = tuple(int(part) for part in requested.split('.'))
            if version <= last_stable:
                sys.exit(f'Version {requested} must be newer than {text(last_stable)}.')
        else:
            version = last_stable[:2] + (last_stable[2] + 1,)
        previous = stable[-1][1] if stable else None
    else:
        pre = versions(PRE)
        count = max((v[3] for v, _ in pre if v[:3] == last_stable), default=0)
        version = last_stable + (count + 1,)
        previous = pre[-1][1] if pre else None
    return text(version), previous


def merged_pulls(previous):
    commits = set(run('git', 'rev-list', f'{previous}..HEAD' if previous else 'HEAD').split())
    pulls = json.loads(run('gh', 'pr', 'list', '--state', 'merged', '--limit', '1000',
                           '--json', 'number,title,author,url,mergeCommit'))
    pulls = [p for p in pulls if p['mergeCommit'] and p['mergeCommit']['oid'] in commits]
    return sorted(pulls, key=lambda p: p['number'])


def notes(tag, previous, pulls):
    lines = ["## What's changed", '']
    if pulls:
        for pull in pulls:
            lines.append(f"- {pull['title']} by @{pull['author']['login']} in {pull['url']}")
    else:
        lines.append(f'No pull requests were merged since {previous or "the first commit"}.')
    repo = os.environ.get('GITHUB_REPOSITORY')
    if repo:
        lines.append('')
        if previous:
            lines.append(f'**Full changelog**: https://github.com/{repo}/compare/{previous}...{tag}')
        else:
            lines.append(f'**Full changelog**: https://github.com/{repo}/commits/{tag}')
    return '\n'.join(lines) + '\n'


def main():
    if len(sys.argv) not in (3, 4) or sys.argv[1] not in ('release', 'prerelease'):
        sys.exit(__doc__)
    kind, notes_file = sys.argv[1], sys.argv[2]
    requested = sys.argv[3].strip() if len(sys.argv) == 4 else ''
    if requested and kind == 'prerelease':
        sys.exit('Prerelease versions are always worked out automatically.')
    version, previous = next_version(kind, requested)
    tag = f'v{version}'
    if run('git', 'tag', '--list', tag).strip():
        sys.exit(f'Tag {tag} already exists.')
    with open(notes_file, 'w', encoding='utf-8') as file:
        file.write(notes(tag, previous, merged_pulls(previous)))
    print(f'version={version}')
    print(f'tag={tag}')
    print(f'previous_tag={previous or ""}')


if __name__ == '__main__':
    main()
