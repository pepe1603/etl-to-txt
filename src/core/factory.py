"""Factory para crear lectores según la extensión del archivo."""

import logging
from pathlib import Path

from src.readers.base_reader import BaseReader
from src.readers.excel_reader import ExcelReader
from src.readers.csv_reader import CsvReader
from src.readers.json_reader import JsonReader
from src.readers.xml_reader import XmlReader
from src.readers.parquet_reader import ParquetReader
from src.core.exceptions import UnsupportedFormatException

logger = logging.getLogger("etl")


class ReaderFactory:
    """Factoría para crear lectores según la extensión del archivo."""

    _readers: dict[str, type[BaseReader]] = {
        ".xlsx": ExcelReader,
        ".csv": CsvReader,
        ".json": JsonReader,
        ".xml": XmlReader,
        ".parquet": ParquetReader,
    }

    @classmethod
    def create(cls, file_path: Path) -> BaseReader:
        """Crea un reader según la extensión del archivo.

        Args:
            file_path: Ruta al archivo.

        Returns:
            Instancia del reader apropiado.

        Raises:
            UnsupportedFormatException: Si la formato no está soportado.
        """
        extension = file_path.suffix.lower()

        reader_class = cls._readers.get(extension)
        if reader_class is None:
            supported = ", ".join(cls._readers.keys())
            logger.error("Formato no soportado: %s (soportados: %s)", extension, supported)
            raise UnsupportedFormatException(
                f"Formato no soportado: {extension}",
                details=f"Formatos soportados: {supported}"
            )

        logger.info("Reader creado para extensión: %s", extension)
        return reader_class()

    @classmethod
    def get_supported_extensions(cls) -> tuple[str, ...]:
        """Retorna todas las extensiones soportadas."""
        return tuple(cls._readers.keys())

    @classmethod
    def register_reader(cls, extension: str, reader_class: type[BaseReader]) -> None:
        """Registra un nuevo reader para una extensión.

        Args:
            extension: Extensión del archivo (ej: '.sqlite').
            reader_class: Clase del reader a registrar.
        """
        cls._readers[extension.lower()] = reader_class
        logger.info("Reader registrado: %s -> %s", extension, reader_class.__name__)
