"""Orquestador principal del flujo ETL."""

import logging
from pathlib import Path

import pandas as pd

from src.config.settings import settings
from src.core.factory import ReaderFactory
from src.core.exceptions import ETLException
from src.models.models import FileInfo, ProcessSummary, ExtractionResult
from src.processors.selector import get_column_infos, select_columns
from src.processors.cleaner import process_extraction

logger = logging.getLogger("etl")


class ETLOrchestrator:
    """Orquestador del flujo ETL completo."""

    def __init__(self) -> None:
        self.file_info: FileInfo | None = None
        self.df: pd.DataFrame | None = None
        self.selected_columns: list[str] = []
        self.extraction_type: int = 1
        self.title: str = ""
        self.description: str = ""
        self.output_filename: str = ""
        self.results: dict[str, ExtractionResult] = {}

    def load_file(self, file_info: FileInfo) -> pd.DataFrame:
        """Carga un archivo usando el reader apropiado."""
        reader = ReaderFactory.create(file_info.path)
        df = reader.read(file_info.path)
        self.file_info = file_info
        self.df = df
        logger.info("Archivo cargado: %s", file_info.name)
        return df

    def get_columns(self) -> list:
        """Retorna información de las columnas del DataFrame."""
        if self.df is None:
            raise ETLException("No hay datos cargados")
        return get_column_infos(self.df)

    def select_and_extract(self, col_indices: list[int]) -> pd.DataFrame:
        """Selecciona columnas y retorna el DataFrame filtrado."""
        if self.df is None:
            raise ETLException("No hay datos cargados")

        selected_df = select_columns(self.df, col_indices)
        self.selected_columns = [str(selected_df.columns[i]) for i in range(len(selected_df.columns))]
        return selected_df

    def process(self, selected_df: pd.DataFrame) -> dict[str, ExtractionResult]:
        """Procesa la extracción de datos."""
        self.results = process_extraction(selected_df, self.selected_columns, self.extraction_type)
        return self.results

    def build_summary(self) -> ProcessSummary:
        """Construye el resumen del proceso."""
        if self.file_info is None:
            raise ETLException("No hay archivo cargado")

        return ProcessSummary(
            source_file=self.file_info.name,
            source_format=self.file_info.extension,
            columns_extracted=self.selected_columns,
            extraction_type=self.extraction_type,
            title=self.title,
            description=self.description,
            output_file=f"data/output/{self.output_filename}",
            results=self.results,
        )
