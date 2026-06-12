"""Lector de archivos JSON (.json)."""

import logging
from pathlib import Path

import pandas as pd

from src.readers.base_reader import BaseReader
from src.core.exceptions import FileReadException

logger = logging.getLogger("etl")


class JsonReader(BaseReader):
    """Lector para archivos JSON (.json)."""

    @property
    def supported_extensions(self) -> tuple[str, ...]:
        return (".json",)

    def validate(self, file_path: Path) -> bool:
        """Valida que el archivo es un JSON válido."""
        if not file_path.exists():
            return False
        if file_path.suffix.lower() not in self.supported_extensions:
            return False
        try:
            pd.read_json(file_path, nrows=1)
            return True
        except Exception:
            return False

    def read(self, file_path: Path) -> pd.DataFrame:
        """Lee un archivo JSON y retorna un DataFrame."""
        try:
            df = pd.read_json(file_path, encoding="utf-8")
            logger.info("JSON cargado: %d filas, %d columnas", len(df), len(df.columns))
            return df
        except Exception as exc:
            logger.error("Error al leer JSON '%s': %s", file_path.name, exc)
            raise FileReadException(
                f"No se pudo leer el archivo JSON: {file_path.name}",
                details=str(exc)
            ) from exc
