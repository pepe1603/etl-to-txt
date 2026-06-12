"""Procesador para ordenamiento de datos."""

import logging

import pandas as pd

logger = logging.getLogger("etl")


def sort_series(series: pd.Series, ascending: bool = True) -> pd.Series:
    """Ordena una Serie alfabéticamente.

    Args:
        series: Serie a ordenar.
        ascending: True para orden ascendente, False para descendente.

    Returns:
        Serie ordenada.
    """
    sorted_series = series.sort_values(ascending=ascending).reset_index(drop=True)
    logger.debug("Serie ordenada: %d elementos", len(sorted_series))
    return sorted_series


def remove_duplicates(series: pd.Series) -> tuple[pd.Series, int]:
    """Elimina duplicados de una Serie.

    Args:
        series: Serie de la cual eliminar duplicados.

    Returns:
        Tupla con (Serie sin duplicados, cantidad eliminada).
    """
    original_count = len(series)
    unique_series = series.drop_duplicates().reset_index(drop=True)
    removed_count = original_count - len(unique_series)

    logger.debug("Duplicados eliminados: %d", removed_count)
    return unique_series, removed_count
