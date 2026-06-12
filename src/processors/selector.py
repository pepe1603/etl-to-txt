"""Procesador para selección de columnas."""

import logging

import pandas as pd

from src.models.models import ColumnInfo

logger = logging.getLogger("etl")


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


def select_columns(df: pd.DataFrame, col_indices: list[int]) -> pd.DataFrame:
    """Selecciona columnas del DataFrame por índices.

    Args:
        df: DataFrame original.
        col_indices: Lista de índices (0-based) de columnas a seleccionar.

    Returns:
        DataFrame con solo las columnas seleccionadas.
    """
    selected_cols = [df.columns[i] for i in col_indices]
    result = df[selected_cols].copy()
    logger.info("Columnas seleccionadas: %s", [str(c) for c in selected_cols])
    return result
