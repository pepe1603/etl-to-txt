"""Validadores para datos de entrada y archivos."""

import logging
import re
from pathlib import Path
from typing import Optional

from src.config.settings import FILENAME_PATTERN

logger = logging.getLogger("etl")


def validate_filename_format(filename: str) -> bool:
    """Valida que el nombre del archivo cumpla el patrón esperado."""
    return bool(FILENAME_PATTERN.match(filename))


def parse_filename(filename: str) -> Optional[dict[str, str]]:
    """Extrae las partes de un nombre de archivo válido."""
    if not validate_filename_format(filename):
        return None

    stem = Path(filename).stem
    parts = stem.rsplit("_", 2)
    if len(parts) != 3:
        return None

    return {
        "base": parts[0],
        "date": parts[1],
        "time": parts[2],
    }


def validate_output_filename(filename: str) -> bool:
    """Valida que un nombre de archivo sea válido para el SO."""
    invalid_chars = '<>:"/\\|?*'
    for ch in invalid_chars:
        if ch in filename:
            return False

    if not filename or len(filename) > 200:
        return False

    return True


def validate_column_indices(raw_input: str, max_columns: int) -> Optional[list[int]]:
    """Valida y parsea índices de columnas ingresados."""
    raw_input = raw_input.strip()
    if not raw_input:
        return None

    parts = [p.strip() for p in raw_input.split(",")]
    indices: list[int] = []

    for part in parts:
        if not part:
            return None

        try:
            idx = int(part)
        except ValueError:
            return None

        if idx < 1 or idx > max_columns:
            return None

        zero_based = idx - 1
        if zero_based in indices:
            return None

        indices.append(zero_based)

    return indices
