"""Modelos de datos para el proyecto ETL."""

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


@dataclass
class ExcelFileInfo:
    """Información de un archivo Excel detectado."""

    path: Path
    name: str
    base_name: str
    date_str: str
    time_str: str
    size_bytes: int
    modified_timestamp: float

    @property
    def size_formatted(self) -> str:
        """Retorna el tamaño formateado en KB/MB."""
        if self.size_bytes < 1024:
            return f"{self.size_bytes} B"
        elif self.size_bytes < 1024 * 1024:
            return f"{self.size_bytes / 1024:.1f} KB"
        else:
            return f"{self.size_bytes / (1024 * 1024):.1f} MB"


@dataclass
class ColumnInfo:
    """Información de una columna del Excel."""

    index: int
    name: str
    display_name: str
    dtype: str
    non_null_count: int
    null_count: int


@dataclass
class ExtractionStats:
    """Estadísticas del proceso de extracción."""

    original_count: int = 0
    na_removed: int = 0
    empty_removed: int = 0
    duplicates_removed: int = 0
    exported_count: int = 0


@dataclass
class ExtractionResult:
    """Resultado de la extracción de una columna."""

    column_name: str
    final_data: list[str] = field(default_factory=list)
    stats: ExtractionStats = field(default_factory=ExtractionStats)


@dataclass
class ProcessSummary:
    """Resumen completo del proceso ETL."""

    source_file: str
    columns_extracted: list[str]
    extraction_type: int
    title: str
    description: str
    output_file: str
    results: dict[str, ExtractionResult] = field(default_factory=dict)

    @property
    def total_original(self) -> int:
        return sum(r.stats.original_count for r in self.results.values())

    @property
    def total_exported(self) -> int:
        return sum(r.stats.exported_count for r in self.results.values())

    @property
    def total_duplicates(self) -> int:
        return sum(r.stats.duplicates_removed for r in self.results.values())

    @property
    def total_empty(self) -> int:
        return sum(r.stats.na_removed + r.stats.empty_removed for r in self.results.values())
