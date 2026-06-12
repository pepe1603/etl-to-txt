"""Componentes de tablas Rich para visualización de datos."""

from typing import Sequence

from rich.table import Table
from rich.panel import Panel
from rich.text import Text

from src.ui.console import console
from src.ui.styles import COLORS, PANEL_BORDER_INFO, PANEL_BORDER_SUCCESS, ICONS
from src.models.models import ColumnInfo, FileInfo, ProcessSummary


def create_columns_table(columns: Sequence[ColumnInfo]) -> Table:
    """Crea una tabla Rich con las columnas del DataFrame."""
    table = Table(
        show_header=True,
        header_style=f"bold {COLORS['primary']}",
        border_style=PANEL_BORDER_INFO,
        show_lines=False,
        padding=(0, 1),
    )

    table.add_column("#", justify="right", style=COLORS["muted"], width=4)
    table.add_column("Columna", style=COLORS["text"], min_width=20)
    table.add_column("Tipo", style=COLORS["secondary"], width=10)
    table.add_column("No Nulos", justify="right", style=COLORS["success"], width=10)
    table.add_column("Nulos", justify="right", style=COLORS["warning"], width=8)

    for col in columns:
        table.add_row(
            str(col.index),
            col.display_name,
            col.dtype,
            str(col.non_null_count),
            str(col.null_count),
        )

    return table


def create_file_info_panel(file_info: FileInfo, row_count: int, col_count: int) -> Panel:
    """Crea un panel con la información del archivo."""
    content = Text()
    content.append("Nombre:      ", style=COLORS["muted"])
    content.append(f"{file_info.name}\n", style=COLORS["text"])
    content.append("Formato:     ", style=COLORS["muted"])
    content.append(f"{file_info.extension}\n", style=COLORS["secondary"])
    content.append("Tamaño:      ", style=COLORS["muted"])
    content.append(f"{file_info.size_formatted}\n", style=COLORS["text"])
    content.append("Filas:       ", style=COLORS["muted"])
    content.append(f"{row_count:,}\n", style=COLORS["success"])
    content.append("Columnas:    ", style=COLORS["muted"])
    content.append(f"{col_count}", style=COLORS["success"])

    return Panel(
        content,
        title="[bold cyan]Archivo Detectado[/bold cyan]",
        border_style=PANEL_BORDER_INFO,
        padding=(1, 2),
    )


def create_summary_panel(summary: ProcessSummary) -> Panel:
    """Crea un panel con el resumen del proceso."""
    content = Text()

    content.append("Archivo origen:\n", style=COLORS["muted"])
    content.append(f"  {summary.source_file} ({summary.source_format})\n\n", style=COLORS["text"])

    content.append("Columnas extraídas:\n", style=COLORS["muted"])
    content.append(f"  {', '.join(summary.columns_extracted)}\n\n", style=COLORS["text"])

    content.append("Registros originales:  ", style=COLORS["muted"])
    content.append(f"{summary.total_original:,}\n", style=COLORS["text"])

    content.append("Registros exportados:  ", style=COLORS["muted"])
    content.append(f"{summary.total_exported:,}\n", style=COLORS["success"])

    content.append("Duplicados eliminados: ", style=COLORS["muted"])
    content.append(f"{summary.total_duplicates:,}\n", style=COLORS["warning"])

    content.append("Valores vacíos:        ", style=COLORS["muted"])
    content.append(f"{summary.total_empty:,}\n\n", style=COLORS["warning"])

    content.append("Archivo generado:\n", style=COLORS["muted"])
    content.append(f"  {summary.output_file}", style=f"bold {COLORS['success']}")

    return Panel(
        content,
        title="[bold green]RESUMEN DEL PROCESO[/bold green]",
        border_style=PANEL_BORDER_SUCCESS,
        padding=(1, 2),
    )


def create_validation_table(files: list[dict[str, str]]) -> Table:
    """Crea una tabla para mostrar resultados de validación."""
    table = Table(
        show_header=True,
        header_style=f"bold {COLORS['primary']}",
        border_style=PANEL_BORDER_INFO,
        show_lines=True,
    )

    table.add_column("Archivo", style=COLORS["text"], min_width=30)
    table.add_column("Tamaño", justify="right", style=COLORS["secondary"], width=10)
    table.add_column("Formato", justify="center", width=14)
    table.add_column("Legible", justify="center", width=10)

    for f in files:
        fmt_ok = f["format"] == "OK"
        read_ok = f["readable"] == "OK"
        fmt_status = f"[green]{ICONS['success']}[/green]" if fmt_ok else f"[red]{f['format']}[/red]"
        read_status = f"[green]{ICONS['success']}[/green]" if read_ok else f"[red]{ICONS['error']}[/red]"
        table.add_row(f["name"], f["size"], fmt_status, read_status)

    return table


def create_formats_table(formats: tuple[str, ...]) -> Panel:
    """Crea un panel con los formatos soportados."""
    content = Text()
    for fmt in formats:
        content.append(f"  {ICONS['bullet']} {fmt}\n", style=COLORS["text"])

    return Panel(
        content,
        title="[bold cyan]FORMATOS SOPORTADOS[/bold cyan]",
        border_style=PANEL_BORDER_INFO,
        padding=(1, 2),
    )
