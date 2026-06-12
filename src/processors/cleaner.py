"""Procesador para limpieza básica de datos."""

import logging

import pandas as pd

from src.models.models import ExtractionStats, ExtractionResult

logger = logging.getLogger("etl")


def clean_series(series: pd.Series) -> tuple[pd.Series, ExtractionStats]:
    """Aplica limpieza básica a una Serie.

    Operaciones:
    - Eliminar valores null/NaN
    - Eliminar valores vacíos
    - Eliminar espacios al inicio y final
    """
    original_count = len(series)

    null_mask = series.isna() | series.isnull()
    na_count = int(null_mask.sum())

    str_series = series.astype(str)[~null_mask]

    empty_mask = str_series.str.strip() == ""
    str_series_clean = str_series[~empty_mask]
    empty_count = int(empty_mask.sum())

    str_series_final = str_series_clean.str.strip()

    stats = ExtractionStats(
        original_count=original_count,
        na_removed=na_count,
        empty_removed=empty_count,
    )

    return str_series_final.reset_index(drop=True), stats


def process_column(
    df: pd.DataFrame,
    col_name: str,
    extraction_type: int,
) -> ExtractionResult:
    """Procesa una columna según el tipo de extracción.

    Args:
        df: DataFrame con los datos.
        col_name: Nombre de la columna a procesar.
        extraction_type: 1=original, 2=limpieza, 3=ambos.

    Returns:
        ExtractionResult con los datos procesados.
    """
    series = df[col_name]
    stats = ExtractionStats(original_count=len(series))

    if extraction_type == 1:
        vals = series.dropna().astype(str).str.strip()
        unique_vals = vals.drop_duplicates()
        stats.duplicates_removed = len(vals) - len(unique_vals)
        final_data = unique_vals.sort_values().reset_index(drop=True)
        stats.exported_count = len(final_data)

    elif extraction_type == 2:
        cleaned, clean_stats = clean_series(series)
        stats.na_removed = clean_stats.na_removed
        stats.empty_removed = clean_stats.empty_removed
        unique_vals = cleaned.drop_duplicates()
        stats.duplicates_removed = len(cleaned) - len(unique_vals)
        final_data = unique_vals.sort_values().reset_index(drop=True)
        stats.exported_count = len(final_data)

    else:
        vals = series.dropna().astype(str).str.strip()
        unique_orig = vals.drop_duplicates()

        cleaned, clean_stats = clean_series(series)
        unique_clean = cleaned.drop_duplicates()

        stats.na_removed = clean_stats.na_removed
        stats.empty_removed = clean_stats.empty_removed
        stats.duplicates_removed = len(cleaned) - len(unique_clean)

        all_vals = pd.concat([unique_orig, unique_clean]).drop_duplicates()
        final_data = all_vals.sort_values().reset_index(drop=True)
        stats.exported_count = len(final_data)

    return ExtractionResult(
        column_name=col_name,
        final_data=final_data.tolist(),
        stats=stats,
    )


def process_extraction(
    df: pd.DataFrame,
    col_names: list[str],
    extraction_type: int,
) -> dict[str, ExtractionResult]:
    """Procesa la extracción de múltiples columnas."""
    results: dict[str, ExtractionResult] = {}

    for col_name in col_names:
        result = process_column(df, col_name, extraction_type)
        results[col_name] = result
        logger.debug(
            "Columna '%s': %d originales, %d exportados",
            col_name,
            result.stats.original_count,
            result.stats.exported_count,
        )

    logger.info("Extracción procesada para %d columnas", len(results))
    return results
