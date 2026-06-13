"""Prompts interactivos usando Rich."""

from typing import Optional

from rich.prompt import Prompt, Confirm, IntPrompt
import questionary

from src.ui.console import console
from src.ui.styles import COLORS, ICONS
from src.models.models import FileInfo


def prompt_text(message: str, default: Optional[str] = None) -> str:
    """Solicita texto al usuario."""
    return Prompt.ask(
        f"[{COLORS['primary']}]{ICONS['arrow']} {message}[/{COLORS['primary']}]",
        default=default,
        console=console,
    )


def prompt_confirm(message: str, default: bool = False) -> bool:
    """Solicita confirmación Sí/No."""
    return Confirm.ask(
        f"[{COLORS['primary']}]{ICONS['arrow']} {message}[/{COLORS['primary']}]",
        default=default,
        console=console,
    )


def prompt_columns(max_columns: int) -> list[int]:
    """Solicita selección de columnas (una o varias separadas por coma)."""
    console.print()
    console.print(f"[{COLORS['info']}]{ICONS['info']} Ingrese un número para una columna, o varios separados por coma (ej: 1,3,5)[/{COLORS['info']}]")

    while True:
        raw = Prompt.ask(
            f"[{COLORS['primary']}]{ICONS['arrow']} Seleccione columnas[/{COLORS['primary']}]",
            console=console,
        ).strip()

        if not raw:
            console.print(f"[{COLORS['error']}]{ICONS['error']} Entrada vacía[/{COLORS['error']}]")
            continue

        parts = [p.strip() for p in raw.split(",")]
        indices: list[int] = []
        valid = True

        for part in parts:
            if not part:
                console.print(f"[{COLORS['error']}]{ICONS['error']} Valor vacío entre comas[/{COLORS['error']}]")
                valid = False
                break
            try:
                idx = int(part)
            except ValueError:
                console.print(f"[{COLORS['error']}]{ICONS['error']} '{part}' no es un número[/{COLORS['error']}]")
                valid = False
                break

            if idx < 1 or idx > max_columns:
                console.print(f"[{COLORS['error']}]{ICONS['error']} Índice {idx} fuera de rango (1-{max_columns})[/{COLORS['error']}]")
                valid = False
                break

            zero_based = idx - 1
            if zero_based in indices:
                console.print(f"[{COLORS['error']}]{ICONS['error']} Índice {idx} duplicado[/{COLORS['error']}]")
                valid = False
                break

            indices.append(zero_based)

        if valid and indices:
            return indices


def prompt_extraction_type() -> int:
    """Solicita el tipo de extracción."""
    console.print()
    console.print(f"[{COLORS['info']}]Tipo de extracción:[/{COLORS['info']}]")
    console.print(f"  [1] Valores originales")
    console.print(f"  [2] Aplicar limpieza básica")
    console.print(f"  [3] Ambos")

    while True:
        choice = Prompt.ask(
            f"[{COLORS['primary']}]{ICONS['arrow']} Seleccione opción[/{COLORS['primary']}]",
            choices=["1", "2", "3"],
            console=console,
        )
        return int(choice)


def prompt_file_selection(files: list[str]) -> int:
    """Solicita al usuario seleccionar un archivo de una lista.

    Returns:
        Índice (0-based) del archivo seleccionado.
    """
    console.print()
    console.print(f"[{COLORS['info']}]{ICONS['info']} Archivos encontrados:[/{COLORS['info']}]")
    for i, name in enumerate(files, start=1):
        console.print(f"  [{i}] {name}")

    console.print()
    console.print(f"  [0] Archivo más reciente (primero de la lista)")

    while True:
        choice = Prompt.ask(
            f"[{COLORS['primary']}]{ICONS['arrow']} Seleccione archivo[/{COLORS['primary']}]",
            console=console,
        ).strip()

        try:
            idx = int(choice)
            if idx == 0:
                return 0
            if 1 <= idx <= len(files):
                return idx - 1
            console.print(f"[{COLORS['error']}]{ICONS['error']} Opción fuera de rango[/{COLORS['error']}]")
        except ValueError:
            console.print(f"[{COLORS['error']}]{ICONS['error']} Ingrese un número válido[/{COLORS['error']}]")


def prompt_file_checkbox(files: list[FileInfo]) -> FileInfo:
    """Solicita al usuario seleccionar un archivo usando checkboxes interactivos.
    
    Args:
        files: Lista de archivos disponibles (ordenados por fecha, más reciente primero).
        
    Returns:
        El FileInfo seleccionado por el usuario.
    """
    console.print()
    console.print(f"[{COLORS['info']}]{ICONS['info']} Seleccione un archivo (↑↓ navegar, Enter confirmar):[/{COLORS['info']}]")
    
    choices = []
    for i, file_info in enumerate(files):
        label = f"{file_info.name} ({file_info.size_formatted})"
        if i == 0:
            label += " [más reciente]"
        choices.append(questionary.Choice(title=label, value=file_info))
    
    selected = questionary.select(
        message="",
        choices=choices,
        default=choices[0],
        qmark="",
        pointer="→",
    ).ask()
    
    if selected is None:
        console.print(f"[{COLORS['error']}]{ICONS['error']} Selección cancelada[/{COLORS['error']}]")
        raise KeyboardInterrupt()
    
    return selected
