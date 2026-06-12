"""Lector de archivos Parquet (.parquet)."""

import logging
from pathlib import Path

import pandas as pd

from src.readers.base_reader import BaseReader
from src.core.exceptions import FileReadException

logger = logging.getLogger("etl")


class ParquetReader(BaseReader):
    """Lector para archivos Parquet (.parquet)."""

    @property
    def supported_extensions(self) -> tuple[str, ...]:
        return (".parquet",)

    def validate(self, file_path: Path) -> bool:
        """Valida que el archivo es un Parquet válido."""
        if not file_path.exists():
            return False
        if file_path.suffix.lower() not in self.supported_extensions:
            return False
        try:
            pd.read_parquet(file_path)
            return True
        except Exception:
            return False

    def read(self, file_path: Path) -> pd.DataFrame:
        """Lee un archivo Parquet y retorna un DataFrame."""
        try:
            df = pd.read_parquet(file_path)
            logger.info("Parquet cargado: %d filas, %d columnas", len(df), len(df.columns))
            return df
        except Exception as exc:
            logger.error("Error al leer Parquet '%s': %s", file_path.name, exc)
            raise FileReadException(
                f"No se pudo leer el archivo Parquet: {file_path.name}",
                details=str(exc)
            ) from exc
