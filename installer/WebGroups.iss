; Inno Setup script for the WebGroups installer.
; Build with: iscc /DAppVersion=0.0.1 installer\WebGroups.iss
; after PyInstaller has produced dist\WebGroups.

#ifndef AppVersion
  #define AppVersion "0.0.0"
#endif

[Setup]
AppId={{6F0C2B7E-3E7A-4C1B-9B0E-57A1D3C9E2B4}
AppName=WebGroups
AppVersion={#AppVersion}
AppPublisher=ChoiceZero
AppPublisherURL=https://github.com/ChoiceZero/WebGroups
VersionInfoVersion={#AppVersion}
; WebGroups keeps its data next to the program, so install per user where it can write.
PrivilegesRequired=lowest
DefaultDirName={localappdata}\Programs\WebGroups
DefaultGroupName=WebGroups
DisableProgramGroupPage=yes
UninstallDisplayIcon={app}\WebGroups.exe
SetupIconFile=..\resouces\Cover.ico
LicenseFile=..\LICENSE
OutputDir=..\dist
OutputBaseFilename=WebGroups-{#AppVersion}-setup
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"; Flags: unchecked

[Files]
Source: "..\dist\WebGroups\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs
; Keep the user's language and theme choices across upgrades.
Source: "..\settings.json"; DestDir: "{app}"; Flags: onlyifdoesntexist uninsneveruninstall

[Icons]
Name: "{group}\WebGroups"; Filename: "{app}\WebGroups.exe"; WorkingDir: "{app}"
Name: "{autodesktop}\WebGroups"; Filename: "{app}\WebGroups.exe"; WorkingDir: "{app}"; Tasks: desktopicon

[Run]
Filename: "{app}\WebGroups.exe"; WorkingDir: "{app}"; Description: "{cm:LaunchProgram,WebGroups}"; Flags: nowait postinstall skipifsilent
