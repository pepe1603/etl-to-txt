"""Prompts interactivos usando Rich."""

from typing import Optional

from rich.prompt import Prompt, Confirm, IntPrompt

from src.ui.console import console
from src.ui.styles import COLORS, ICONS


def prompt_text(message: str, default: Optional[str] = None) -> str:
    """Solicita texto al usuario."""
    return Prompt.ask(
        f"[{COLORS['primary']}]{ICONS['arrow']} {message}[/{COLORS['primary']}]",
        default=default,
        console=console,
    )


def prompt_int(message: str, min_val: Optional[int] = None, max_val: Optional[int] = None) -> int:
    """Solicita un número entero al usuario."""
    while True:
        value = IntPrompt.ask(
            f"[{COLORS['primary']}]{ICONS['arrow']} {message}[/{COLORS['primary']}]",
            console=console,
        )
        if min_val is not None and value < min_val:
            console.print(f"[{COLORS['error']}]{ICONS['error']} El valor debe ser >= {min_val}[/{COLORS['error']}]")
            continue
        if max_val is not None and value > max_val:
            console.print(f"[{COLORS['error']}]{ICONS['error']} El valor debe ser <= {max_val}[/{COLORS['error']}]")
            continue
        return value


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
