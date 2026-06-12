"""Pantallas y componentes visuales completos."""

from pathlib import Path

from rich.panel import Panel
from rich.align import Align
from rich.text import Text
from rich.rule import Rule

from src.ui.console import console
from src.ui.styles import COLORS, ICONS, PANEL_BORDER_INFO, PANEL_BORDER_SUCCESS, PANEL_BORDER_ERROR
from src.config.settings import settings


def show_banner() -> None:
    """Muestra el banner inicial de la aplicación."""
    banner_text = Text()
    banner_text.append(f"{settings.APP_NAME} v{settings.APP_VERSION}", style=f"bold {COLORS['primary']}")

    panel = Panel(
        Align.center(banner_text),
        border_style=PANEL_BORDER_INFO,
        padding=(1, 4),
    )
    console.print()
    console.print(panel)
    console.print()


def show_instructions() -> None:
    """Muestra instrucciones iniciales."""
    supported = ", ".join(settings.SUPPORTED_FORMATS)

    content = Text()
    content.append("Coloque sus archivos en:\n", style=COLORS["muted"])
    content.append(f"  {settings.INPUT_DIR}\n\n", style=f"bold {COLORS['text']}")
    content.append("Formatos soportados:\n", style=COLORS["muted"])
    content.append(f"  {supported}", style=COLORS["secondary"])

    panel = Panel(
        content,
        title=f"[bold]{ICONS['info']} Instrucciones[/bold]",
        border_style=PANEL_BORDER_INFO,
        padding=(1, 2),
    )
    console.print(panel)
    console.print()


def show_success(message: str) -> None:
    """Muestra un mensaje de éxito."""
    console.print(f"[{COLORS['success']}]{ICONS['success']} {message}[/{COLORS['success']}]")


def show_error(message: str) -> None:
    """Muestra un mensaje de error."""
    console.print(f"[{COLORS['error']}]{ICONS['error']} {message}[/{COLORS['error']}]")


def show_warning(message: str) -> None:
    """Muestra un mensaje de advertencia."""
    console.print(f"[{COLORS['warning']}]{ICONS['warning']} {message}[/{COLORS['warning']}]")


def show_info(message: str) -> None:
    """Muestra un mensaje informativo."""
    console.print(f"[{COLORS['info']}]{ICONS['info']} {message}[/{COLORS['info']}]")


def show_file_generated(filepath: Path) -> None:
    """Muestra mensaje de archivo generado."""
    content = Text()
    content.append(f"{ICONS['file']} Archivo generado:\n", style=COLORS["muted"])
    content.append(f"  {filepath}", style=f"bold {COLORS['success']}")

    panel = Panel(
        content,
        border_style=PANEL_BORDER_SUCCESS,
        padding=(1, 2),
    )
    console.print()
    console.print(panel)


def show_step(step_num: int, title: str) -> None:
    """Muestra el encabezado de un paso del proceso."""
    console.print()
    console.print(Rule(f"[bold {COLORS['primary']}]Paso {step_num}: {title}[/bold {COLORS['primary']}]", style=PANEL_BORDER_INFO))


def show_process_complete() -> None:
    """Muestra mensaje de proceso completado."""
    console.print()
    content = Text()
    content.append(f"{ICONS['rocket']} Proceso finalizado correctamente", style=f"bold {COLORS['success']}")

    panel = Panel(
        Align.center(content),
        border_style=PANEL_BORDER_SUCCESS,
        padding=(1, 2),
    )
    console.print(panel)
    console.print()


def show_error_panel(message: str) -> None:
    """Muestra un panel de error."""
    panel = Panel(
        f"[bold]{message}[/bold]",
        title=f"[bold red]{ICONS['error']} Error[/bold red]",
        border_style=PANEL_BORDER_ERROR,
        padding=(1, 2),
    )
    console.print()
    console.print(panel)


def show_config_info() -> None:
    """Muestra información de configuración."""
    content = Text()
    content.append("Directorio de entrada:\n", style=COLORS["muted"])
    content.append(f"  {settings.INPUT_DIR}\n\n", style=COLORS["text"])
    content.append("Directorio de salida:\n", style=COLORS["muted"])
    content.append(f"  {settings.OUTPUT_DIR}\n\n", style=COLORS["text"])
    content.append("Archivo de log:\n", style=COLORS["muted"])
    content.append(f"  {settings.LOG_FILE}\n\n", style=COLORS["text"])
    content.append("Formatos soportados:\n", style=COLORS["muted"])
    content.append(f"  {', '.join(settings.SUPPORTED_FORMATS)}\n\n", style=COLORS["secondary"])
    content.append("Versión:\n", style=COLORS["muted"])
    content.append(f"  {settings.APP_VERSION}", style=COLORS["success"])

    panel = Panel(
        content,
        title=f"[bold cyan]{ICONS['info']} Configuración[/bold cyan]",
        border_style=PANEL_BORDER_INFO,
        padding=(1, 2),
    )
    console.print()
    console.print(panel)
