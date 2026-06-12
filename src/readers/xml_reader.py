"""Lector de archivos XML (.xml)."""

import logging
from pathlib import Path

import pandas as pd

from src.readers.base_reader import BaseReader
from src.core.exceptions import FileReadException

logger = logging.getLogger("etl")


class XmlReader(BaseReader):
    """Lector para archivos XML (.xml)."""

    @property
    def supported_extensions(self) -> tuple[str, ...]:
        return (".xml",)

    def validate(self, file_path: Path) -> bool:
        """Valida que el archivo es un XML válido."""
        if not file_path.exists():
            return False
        if file_path.suffix.lower() not in self.supported_extensions:
            return False
        try:
            pd.read_xml(file_path, nrows=1)
            return True
        except Exception:
            return False

    def read(self, file_path: Path) -> pd.DataFrame:
        """Lee un archivo XML y retorna un DataFrame."""
        try:
            df = pd.read_xml(file_path, encoding="utf-8")
            logger.info("XML cargado: %d filas, %d columnas", len(df), len(df.columns))
            return df
        except Exception as exc:
            logger.error("Error al leer XML '%s': %s", file_path.name, exc)
            raise FileReadException(
                f"No se pudo leer el archivo XML: {file_path.name}",
                details=str(exc)
            ) from exc
