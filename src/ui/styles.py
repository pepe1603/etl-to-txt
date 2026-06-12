"""Estilos y temas para la interfaz CLI."""

from rich.style import Style
from rich.theme import Theme


ICONS = {
    "success": "✓",
    "warning": "⚠",
    "error": "✗",
    "info": "ℹ",
    "file": "📄",
    "data": "📊",
    "rocket": "🚀",
    "check": "✔",
    "cross": "✘",
    "arrow": "→",
    "bullet": "•",
}

COLORS = {
    "primary": "bright_cyan",
    "secondary": "bright_blue",
    "success": "bright_green",
    "warning": "bright_yellow",
    "error": "bright_red",
    "info": "bright_magenta",
    "muted": "grey70",
    "text": "white",
}

STYLES = {
    "title": Style(color=COLORS["primary"], bold=True),
    "subtitle": Style(color=COLORS["secondary"], bold=True),
    "success": Style(color=COLORS["success"], bold=True),
    "warning": Style(color=COLORS["warning"], bold=True),
    "error": Style(color=COLORS["error"], bold=True),
    "info": Style(color=COLORS["info"]),
    "muted": Style(color=COLORS["muted"], dim=True),
    "highlight": Style(color=COLORS["primary"], bold=True, underline=True),
}

THEME = Theme({
    "info": COLORS["info"],
    "warning": COLORS["warning"],
    "danger": COLORS["error"],
    "success": COLORS["success"],
    "primary": COLORS["primary"],
    "secondary": COLORS["secondary"],
})

PANEL_BORDER_SUCCESS = "green"
PANEL_BORDER_ERROR = "red"
PANEL_BORDER_INFO = "cyan"
PANEL_BORDER_WARNING = "yellow"
