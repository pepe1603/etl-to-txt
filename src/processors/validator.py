"""Procesador para validación de datos."""

import logging
from pathlib import Path

from src.config.settings import settings
from src.models.models import FileInfo

logger = logging.getLogger("etl")


def validate_column_indices(raw_input: str, max_columns: int) -> list[int] | None:
    """Valida y parsea índices de columnas ingresados.

    Args:
        raw_input: Texto ingresado por el usuario (ej: '1,3,5').
        max_columns: Número máximo de columnas disponibles.

    Returns:
        Lista de índices (0-based) o None si hay errores.
    """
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


def validate_output_filename(filename: str) -> bool:
    """Valida que un nombre de archivo sea válido para el SO."""
    invalid_chars = '<>:"/\\|?*'
    for ch in invalid_chars:
        if ch in filename:
            return False

    if not filename or len(filename) > 200:
        return False

    return True


def find_supported_files() -> list[FileInfo]:
    """Busca archivos con formatos soportados en el directorio de entrada."""
    if not settings.INPUT_DIR.exists():
        logger.error("Directorio de entrada no encontrado: %s", settings.INPUT_DIR)
        return []

    files: list[FileInfo] = []
    for fpath in settings.INPUT_DIR.iterdir():
        if fpath.is_file() and fpath.suffix.lower() in settings.SUPPORTED_FORMATS:
            stat = fpath.stat()
            files.append(FileInfo(
                path=fpath,
                name=fpath.name,
                extension=fpath.suffix.lower(),
                size_bytes=stat.st_size,
                modified_timestamp=stat.st_mtime,
            ))

    files.sort(key=lambda x: x.modified_timestamp, reverse=True)
    logger.info("Archivos soportados encontrados: %d", len(files))
    return files


def validate_file_list() -> list[dict[str, str]]:
    """Valida todos los archivos en el directorio de entrada."""
    from src.core.factory import ReaderFactory

    if not settings.INPUT_DIR.exists():
        return []

    results: list[dict[str, str]] = []
    for fpath in sorted(settings.INPUT_DIR.iterdir()):
        if not fpath.is_file():
            continue

        extension = fpath.suffix.lower()
        is_supported = extension in settings.SUPPORTED_FORMATS

        fmt_status = "OK" if is_supported else "NO SOPORTADO"

        readable = "N/A"
        if is_supported:
            try:
                reader = ReaderFactory.create(fpath)
                reader.validate(fpath)
                readable = "OK"
            except Exception:
                readable = "ERROR"

        stat = fpath.stat()
        size_bytes = stat.st_size
        if size_bytes < 1024:
            size_str = f"{size_bytes} B"
        elif size_bytes < 1024 * 1024:
            size_str = f"{size_bytes / 1024:.1f} KB"
        else:
            size_str = f"{size_bytes / (1024 * 1024):.1f} MB"

        results.append({
            "name": fpath.name,
            "size": size_str,
            "format": fmt_status,
            "readable": readable,
        })

    return results
