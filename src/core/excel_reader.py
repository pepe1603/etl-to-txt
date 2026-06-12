"""Módulo para detección y lectura de archivos Excel."""

import logging
from datetime import datetime
from pathlib import Path
from typing import Optional

import pandas as pd

from src.config.settings import INPUT_DIR
from src.core.models import ExcelFileInfo, ColumnInfo
from src.core.validators import parse_filename

logger = logging.getLogger("etl")


def find_latest_excel() -> Optional[ExcelFileInfo]:
    """Busca el archivo .xlsx más reciente en el directorio de entrada."""
    if not INPUT_DIR.exists():
        logger.error("Directorio de entrada no encontrado: %s", INPUT_DIR)
        return None

    xlsx_files = list(INPUT_DIR.glob("*.xlsx"))

    if not xlsx_files:
        logger.error("No se encontraron archivos .xlsx en %s", INPUT_DIR)
        return None

    valid_files: list[tuple[Path, datetime]] = []
    for fpath in xlsx_files:
        parsed = parse_filename(fpath.name)
        if parsed is None:
            logger.warning("Archivo ignorado (formato inválido): %s", fpath.name)
            continue

        try:
            dt = datetime.strptime(
                f"{parsed['date']}_{parsed['time']}", "%Y%m%d_%H%M%S"
            )
            valid_files.append((fpath, dt))
        except ValueError:
            logger.warning("Archivo ignorado (fecha inválida): %s", fpath.name)
            continue

    if not valid_files:
        logger.error("Ningún archivo .xlsx válido encontrado")
        return None

    valid_files.sort(key=lambda x: x[1], reverse=True)
    latest_path = valid_files[0][0]
    parsed = parse_filename(latest_path.name)

    if parsed is None:
        return None

    stat = latest_path.stat()
    file_info = ExcelFileInfo(
        path=latest_path,
        name=latest_path.name,
        base_name=parsed["base"],
        date_str=parsed["date"],
        time_str=parsed["time"],
        size_bytes=stat.st_size,
        modified_timestamp=stat.st_mtime,
    )

    logger.info("Archivo detectado: %s", file_info.name)
    return file_info


def load_excel(file_info: ExcelFileInfo) -> Optional[pd.DataFrame]:
    """Carga un archivo Excel en un DataFrame."""
    try:
        df = pd.read_excel(file_info.path, engine="openpyxl")
        logger.info("Archivo cargado: %d filas, %d columnas", len(df), len(df.columns))
        return df
    except Exception as exc:
        logger.error("Error al abrir '%s': %s", file_info.name, exc)
        return None


def get_column_infos(df: pd.DataFrame) -> list[ColumnInfo]:
    """Extrae información de las columnas del DataFrame."""
    columns: list[ColumnInfo] = []

    for i, col in enumerate(df.columns, start=1):
        col_str = str(col)
        is_unnamed = col_str.startswith("Unnamed") or col_str == ""

        display_name = "(SIN NOMBRE)" if is_unnamed else col_str
        dtype = str(df[col].dtype)
        non_null = int(df[col].notna().sum())
        null_count = int(df[col].isna().sum())

        columns.append(ColumnInfo(
            index=i,
            name=col_str,
            display_name=display_name,
            dtype=dtype,
            non_null_count=non_null,
            null_count=null_count,
        ))

    return columns


def find_all_excel_files() -> list[dict[str, str]]:
    """Lista todos los archivos .xlsx con su estado de validación."""
    if not INPUT_DIR.exists():
        return []

    results: list[dict[str, str]] = []
    for fpath in sorted(INPUT_DIR.glob("*.xlsx")):
        parsed = parse_filename(fpath.name)
        fmt_status = "OK" if parsed else "INVALID"

        readable = "OK"
        try:
            pd.read_excel(fpath, engine="openpyxl", nrows=1)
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
