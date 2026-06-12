"""Lector de archivos Excel (.xlsx)."""

import logging
from pathlib import Path

import pandas as pd

from src.readers.base_reader import BaseReader
from src.core.exceptions import FileReadException

logger = logging.getLogger("etl")


class ExcelReader(BaseReader):
    """Lector para archivos Excel (.xlsx)."""

    @property
    def supported_extensions(self) -> tuple[str, ...]:
        return (".xlsx",)

    def validate(self, file_path: Path) -> bool:
        """Valida que el archivo es un Excel válido."""
        if not file_path.exists():
            return False
        if file_path.suffix.lower() not in self.supported_extensions:
            return False
        try:
            pd.read_excel(file_path, engine="openpyxl", nrows=1)
            return True
        except Exception:
            return False

    def read(self, file_path: Path) -> pd.DataFrame:
        """Lee un archivo Excel y retorna un DataFrame."""
        try:
            df = pd.read_excel(file_path, engine="openpyxl")
            logger.info("Excel cargado: %d filas, %d columnas", len(df), len(df.columns))
            return df
        except Exception as exc:
            logger.error("Error al leer Excel '%s': %s", file_path.name, exc)
            raise FileReadException(
                f"No se pudo leer el archivo Excel: {file_path.name}",
                details=str(exc)
            ) from exc
