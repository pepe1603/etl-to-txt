"""Lector de archivos CSV (.csv)."""

import logging
from pathlib import Path

import pandas as pd

from src.readers.base_reader import BaseReader
from src.core.exceptions import FileReadException

logger = logging.getLogger("etl")


class CsvReader(BaseReader):
    """Lector para archivos CSV (.csv)."""

    @property
    def supported_extensions(self) -> tuple[str, ...]:
        return (".csv",)

    def validate(self, file_path: Path) -> bool:
        """Valida que el archivo es un CSV válido."""
        if not file_path.exists():
            return False
        if file_path.suffix.lower() not in self.supported_extensions:
            return False
        try:
            pd.read_csv(file_path, nrows=1)
            return True
        except Exception:
            return False

    def read(self, file_path: Path) -> pd.DataFrame:
        """Lee un archivo CSV y retorna un DataFrame."""
        try:
            df = pd.read_csv(file_path, encoding="utf-8")
            logger.info("CSV cargado: %d filas, %d columnas", len(df), len(df.columns))
            return df
        except UnicodeDecodeError:
            try:
                df = pd.read_csv(file_path, encoding="latin-1")
                logger.info("CSV cargado (latin-1): %d filas, %d columnas", len(df), len(df.columns))
                return df
            except Exception as exc:
                logger.error("Error al leer CSV '%s': %s", file_path.name, exc)
                raise FileReadException(
                    f"No se pudo leer el archivo CSV: {file_path.name}",
                    details=str(exc)
                ) from exc
        except Exception as exc:
            logger.error("Error al leer CSV '%s': %s", file_path.name, exc)
            raise FileReadException(
                f"No se pudo leer el archivo CSV: {file_path.name}",
                details=str(exc)
            ) from exc
