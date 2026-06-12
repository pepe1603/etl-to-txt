"""Interfaz base para lectores de archivos."""

from abc import ABC, abstractmethod
from pathlib import Path

import pandas as pd


class BaseReader(ABC):
    """Clase base abstracta para todos los lectores de archivos.

    Todos los lectores deben implementar el método read() y retornar un DataFrame.
    """

    @abstractmethod
    def read(self, file_path: Path) -> pd.DataFrame:
        """Lee un archivo y retorna un DataFrame.

        Args:
            file_path: Ruta al archivo a leer.

        Returns:
            DataFrame con los datos del archivo.

        Raises:
            FileReadException: Si no se puede leer el archivo.
        """
        raise NotImplementedError

    @abstractmethod
    def validate(self, file_path: Path) -> bool:
        """Valida que el archivo puede ser leído por este reader.

        Args:
            file_path: Ruta al archivo a validar.

        Returns:
            True si el archivo es válido, False en caso contrario.
        """
        raise NotImplementedError

    @property
    @abstractmethod
    def supported_extensions(self) -> tuple[str, ...]:
        """Retorna las extensiones soportadas por este reader."""
        raise NotImplementedError
