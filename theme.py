"""shadcn/ui-inspired theme for WebGroups (Qt stylesheet, palette and icons).

Colors follow shadcn/ui's "zinc" palette. Icons are drawn from Lucide
(https://lucide.dev, ISC license) path data.
"""
import os

from PySide6.QtCore import QByteArray, QRectF, Qt
from PySide6.QtGui import QColor, QFont, QIcon, QPainter, QPalette, QPixmap
from PySide6.QtSvg import QSvgRenderer
from PySide6.QtWidgets import QApplication, QStyledItemDelegate

TOKENS = {
    'light': {
        'window': '#fafafa',
        'background': '#ffffff',
        'foreground': '#09090b',
        'card': '#ffffff',
        'muted': '#f4f4f5',
        'muted_foreground': '#71717a',
        'accent': '#f4f4f5',
        'accent_foreground': '#18181b',
        'border': '#e4e4e7',
        'input': '#e4e4e7',
        'ring': '#a1a1aa',
        'primary': '#18181b',
        'primary_hover': '#27272a',
        'primary_foreground': '#fafafa',
        'secondary': '#f4f4f5',
        'secondary_hover': '#e4e4e7',
        'secondary_foreground': '#18181b',
        'destructive': '#dc2626',
        'destructive_hover': '#b91c1c',
        'destructive_foreground': '#ffffff',
        'tab_active': '#ffffff',
        'scrollbar': '#d4d4d8',
    },
    'dark': {
        'window': '#09090b',
        'background': '#09090b',
        'foreground': '#fafafa',
        'card': '#18181b',
        'muted': '#27272a',
        'muted_foreground': '#a1a1aa',
        'accent': '#27272a',
        'accent_foreground': '#fafafa',
        'border': '#27272a',
        'input': '#3f3f46',
        'ring': '#71717a',
        'primary': '#e4e4e7',
        'primary_hover': '#d4d4d8',
        'primary_foreground': '#18181b',
        'secondary': '#27272a',
        'secondary_hover': '#3f3f46',
        'secondary_foreground': '#fafafa',
        'destructive': '#b91c1c',
        'destructive_hover': '#991b1b',
        'destructive_foreground': '#fafafa',
        'tab_active': '#09090b',
        'scrollbar': '#3f3f46',
    },
}

FONT_FAMILIES = ['Inter', 'Geist', 'Segoe UI', 'SF Pro Text', 'Noto Sans',
                 'Cantarell', 'Helvetica Neue', 'Arial']

_ICONS = {
    'plus': '<path d="M5 12h14"/><path d="M12 5v14"/>',
    'trash': '<path d="M3 6h18"/><path d="M19 6v14c0 1-1 2-2 2H7c-1 0-2-1-2-2V6"/>'
             '<path d="M8 6V4c0-1 1-2 2-2h4c1 0 2 1 2 2v2"/>'
             '<path d="M10 11v6"/><path d="M14 11v6"/>',
    'pencil': '<path d="M21.174 6.812a1 1 0 0 0-3.986-3.987L3.842 16.174a2 2 0 0 0-.5.83'
              'l-1.321 4.352a.5.5 0 0 0 .623.622l4.353-1.32a2 2 0 0 0 .83-.497z"/>'
              '<path d="m15 5 4 4"/>',
    'search': '<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>',
    'x': '<path d="M18 6 6 18"/><path d="m6 6 12 12"/>',
    'external-link': '<path d="M15 3h6v6"/><path d="M10 14 21 3"/>'
                     '<path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/>',
    'youtube': '<path d="M2.5 17a24.12 24.12 0 0 1 0-10 2 2 0 0 1 1.4-1.4 49.56 49.56 0 0 1 16.2 0'
               'A2 2 0 0 1 21.5 7a24.12 24.12 0 0 1 0 10 2 2 0 0 1-1.4 1.4 49.55 49.55 0 0 1-16.2 0'
               'A2 2 0 0 1 2.5 17"/><path d="m10 15 5-3-5-3z"/>',
    'list-video': '<path d="M12 12H3"/><path d="M16 6H3"/><path d="M12 18H3"/>'
                  '<path d="m16 12 5 3-5 3v-6Z"/>',
    'save': '<path d="M15.2 3a2 2 0 0 1 1.4.6l3.8 3.8a2 2 0 0 1 .6 1.4V19a2 2 0 0 1-2 2H5'
            'a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2z"/><path d="M17 21v-7a1 1 0 0 0-1-1H8a1 1 0 0 0-1 1v7"/>'
            '<path d="M7 3v4a1 1 0 0 0 1 1h7"/>',
    'arrow-left': '<path d="m12 19-7-7 7-7"/><path d="M19 12H5"/>',
    'arrow-right': '<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>',
    'house': '<path d="M15 21v-8a1 1 0 0 0-1-1h-4a1 1 0 0 0-1 1v8"/>'
             '<path d="M3 10a2 2 0 0 1 .709-1.528l7-5.999a2 2 0 0 1 2.582 0l7 5.999A2 2 0 0 1 21 10v9'
             'a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>',
    'rotate-cw': '<path d="M21 12a9 9 0 1 1-9-9c2.52 0 4.93 1 6.74 2.74L21 8"/><path d="M21 3v5h-5"/>',
    'folder': '<path d="M20 20a2 2 0 0 0 2-2V8a2 2 0 0 0-2-2h-7.9a2 2 0 0 1-1.69-.9L9.6 3.9'
              'A2 2 0 0 0 7.93 3H4a2 2 0 0 0-2 2v13a2 2 0 0 0 2 2Z"/>',
    'globe': '<circle cx="12" cy="12" r="10"/><path d="M12 2a14.5 14.5 0 0 0 0 20 14.5 14.5 0 0 0 0-20"/>'
             '<path d="M2 12h20"/>',
    'chevron-down': '<path d="m6 9 6 6 6-6"/>',
}

_SVG = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" '
        'stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{body}</svg>')


def icon(name, color):
    """Render a Lucide icon in the given color as a crisp, multi-size QIcon."""
    renderer = QSvgRenderer(QByteArray(_SVG.format(color=color, body=_ICONS[name]).encode()))
    result = QIcon()
    for size in (16, 24, 32, 48, 64):
        pixmap = QPixmap(size, size)
        pixmap.fill(Qt.transparent)
        painter = QPainter(pixmap)
        renderer.render(painter, QRectF(0, 0, size, size))
        painter.end()
        result.addPixmap(pixmap)
    return result


class IconDelegate(QStyledItemDelegate):
    """Draws the same leading icon in front of every item of a list."""

    def __init__(self, item_icon, parent=None):
        super().__init__(parent)
        self.item_icon = item_icon

    def initStyleOption(self, option, index):
        super().initStyleOption(option, index)
        option.icon = self.item_icon
        option.features |= option.ViewItemFeature.HasDecoration


def mode_for(settings):
    return 'dark' if str(settings.get('theme', 'light')).lower() == 'dark' else 'light'


def _chevron_path(color):
    """Write the combo box chevron once to a file Qt stylesheets can reference."""
    folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'resouces', 'icons')
    path = os.path.join(folder, 'chevron-down-%s.svg' % color.lstrip('#'))
    if not os.path.exists(path):
        try:
            os.makedirs(folder, exist_ok=True)
            with open(path, 'w', encoding='utf-8') as file:
                file.write(_SVG.format(color=color, body=_ICONS['chevron-down']))
        except OSError:
            pass  # read-only install: the combo box falls back to no arrow
    return path.replace('\\', '/')


def stylesheet(mode):
    t = dict(TOKENS[mode])
    t['chevron'] = _chevron_path(t['muted_foreground'])
    return _QSS % t


def apply(app, mode):
    """Apply the shadcn look (style, font, palette, stylesheet) to the app."""
    t = TOKENS[mode]
    app.setStyle('Fusion')

    font = QFont()
    font.setFamilies(FONT_FAMILIES)
    font.setPixelSize(14)
    app.setFont(font)

    palette = QPalette()
    roles = {
        QPalette.Window: t['window'], QPalette.WindowText: t['foreground'],
        QPalette.Base: t['background'], QPalette.AlternateBase: t['muted'],
        QPalette.Text: t['foreground'], QPalette.Button: t['background'],
        QPalette.ButtonText: t['foreground'], QPalette.ToolTipBase: t['primary'],
        QPalette.ToolTipText: t['primary_foreground'], QPalette.Highlight: t['accent'],
        QPalette.HighlightedText: t['accent_foreground'], QPalette.PlaceholderText: t['muted_foreground'],
        QPalette.Mid: t['border'], QPalette.Midlight: t['border'], QPalette.Light: t['background'],
        QPalette.Dark: t['border'], QPalette.Link: t['foreground'],
    }
    for role, color in roles.items():
        palette.setColor(role, QColor(color))
    palette.setColor(QPalette.Disabled, QPalette.Text, QColor(t['muted_foreground']))
    palette.setColor(QPalette.Disabled, QPalette.ButtonText, QColor(t['muted_foreground']))
    app.setPalette(palette)
    app.setStyleSheet(stylesheet(mode))


_QSS = """
QMainWindow, QDialog, QMessageBox, QInputDialog { background: %(window)s; }
QWidget { color: %(foreground)s; font-size: 14px; }
QToolTip {
    background: %(primary)s; color: %(primary_foreground)s;
    border: none; border-radius: 6px; padding: 4px 8px; font-size: 12px;
}

/* Header */
QFrame#header { background: %(background)s; border: none; border-bottom: 1px solid %(border)s; }
QLabel#brand { font-size: 16px; font-weight: 600; }
QFrame#tabsList { background: %(muted)s; border-radius: 8px; }
QPushButton#tabTrigger {
    background: transparent; color: %(muted_foreground)s; border: 1px solid transparent;
    border-radius: 6px; padding: 4px 14px; min-height: 22px; font-weight: 500;
}
QPushButton#tabTrigger:hover { color: %(foreground)s; }
QPushButton#tabTrigger:checked {
    background: %(tab_active)s; color: %(foreground)s; border: 1px solid %(border)s;
}

/* Tabs pane (bar hidden; driven by the header) */
QTabWidget::pane { border: none; background: transparent; }
QScrollArea, QScrollArea > QWidget > QWidget { background: transparent; border: none; }

/* Cards */
QFrame#card { background: %(card)s; border: 1px solid %(border)s; border-radius: 12px; }
QLabel#cardTitle { font-size: 16px; font-weight: 600; }
QLabel#pageTitle { font-size: 22px; font-weight: 700; }
QLabel#muted { color: %(muted_foreground)s; font-size: 12px; }
QLabel#badge {
    background: %(secondary)s; color: %(secondary_foreground)s; border-radius: 9px;
    padding: 2px 10px; font-size: 12px; font-weight: 600;
}
QFrame#separator { background: %(border)s; border: none; max-height: 1px; min-height: 1px; }

/* Group boxes styled as cards (Options) */
QGroupBox {
    background: %(card)s; border: 1px solid %(border)s; border-radius: 12px;
    margin-top: 0px; padding: 44px 20px 18px 20px; font-size: 15px; font-weight: 600;
}
QGroupBox::title {
    subcontrol-origin: padding; subcontrol-position: top left;
    left: 20px; top: 16px; padding: 0px; color: %(foreground)s;
}
QGroupBox QLabel { font-size: 14px; font-weight: 400; }

/* Buttons: default variant is "outline" */
QPushButton {
    background: %(background)s; color: %(foreground)s; border: 1px solid %(input)s;
    border-radius: 6px; padding: 7px 14px; font-weight: 500; min-height: 20px;
}
QPushButton:hover { background: %(accent)s; color: %(accent_foreground)s; }
QPushButton:pressed { background: %(secondary_hover)s; }
QPushButton:focus { border: 1px solid %(ring)s; }
QPushButton:disabled { color: %(muted_foreground)s; background: %(muted)s; }
QPushButton[variant="primary"] {
    background: %(primary)s; color: %(primary_foreground)s; border: 1px solid %(primary)s;
}
QPushButton[variant="primary"]:hover { background: %(primary_hover)s; border-color: %(primary_hover)s; }
QPushButton[variant="secondary"] {
    background: %(secondary)s; color: %(secondary_foreground)s; border: 1px solid %(secondary)s;
}
QPushButton[variant="secondary"]:hover { background: %(secondary_hover)s; border-color: %(secondary_hover)s; }
QPushButton[variant="destructive"] {
    background: %(destructive)s; color: %(destructive_foreground)s; border: 1px solid %(destructive)s;
}
QPushButton[variant="destructive"]:hover {
    background: %(destructive_hover)s; border-color: %(destructive_hover)s;
}
QPushButton[variant="ghost"] { background: transparent; border: 1px solid transparent; }
QPushButton[variant="ghost"]:hover { background: %(accent)s; }
QPushButton[variant="icon"] {
    background: transparent; border: 1px solid transparent; padding: 7px; min-width: 20px;
}
QPushButton[variant="icon"]:hover { background: %(accent)s; }
QDialogButtonBox QPushButton { min-width: 64px; }

/* Inputs */
QLineEdit, QTextEdit, QPlainTextEdit, QComboBox {
    background: %(background)s; color: %(foreground)s; border: 1px solid %(input)s;
    border-radius: 6px; padding: 7px 10px;
    selection-background-color: %(primary)s; selection-color: %(primary_foreground)s;
}
QLineEdit:focus, QTextEdit:focus, QPlainTextEdit:focus, QComboBox:focus, QComboBox:on {
    border: 1px solid %(ring)s;
}
QComboBox { padding-right: 30px; min-height: 20px; }
QComboBox::drop-down { border: none; width: 28px; subcontrol-origin: padding; subcontrol-position: center right; }
QComboBox::down-arrow { image: url(%(chevron)s); width: 16px; height: 16px; }
QComboBox QAbstractItemView {
    background: %(background)s; border: 1px solid %(border)s; border-radius: 6px;
    padding: 4px; outline: 0; selection-background-color: %(accent)s;
    selection-color: %(accent_foreground)s;
}
QComboBox QAbstractItemView::item { min-height: 28px; padding: 0px 8px; border-radius: 4px; }

/* Lists */
QListWidget, QListView {
    background: transparent; border: none; outline: 0; padding: 0px;
}
QListWidget::item, QListView::item {
    padding: 7px 8px; margin: 1px 0px; border-radius: 6px; color: %(foreground)s;
}
QListWidget::item:hover { background: %(accent)s; }
QListWidget::item:selected {
    background: %(secondary_hover)s; color: %(accent_foreground)s;
}

/* Scrollbars */
QScrollBar:vertical { background: transparent; width: 10px; margin: 2px; }
QScrollBar:horizontal { background: transparent; height: 10px; margin: 2px; }
QScrollBar::handle:vertical { background: %(scrollbar)s; border-radius: 3px; min-height: 24px; }
QScrollBar::handle:horizontal { background: %(scrollbar)s; border-radius: 3px; min-width: 24px; }
QScrollBar::add-line, QScrollBar::sub-line { width: 0px; height: 0px; }
QScrollBar::add-page, QScrollBar::sub-page { background: transparent; }

/* Web view frame */
QFrame#webFrame { background: %(card)s; border: 1px solid %(border)s; border-radius: 12px; }
"""
