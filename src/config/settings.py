"""Configuración global del proyecto ETL Multi-Formato."""

import logging
from dataclasses import dataclass, field
from pathlib import Path


@dataclass(frozen=True)
class Settings:
    """Configuración inmutable de la aplicación."""

    APP_NAME: str = "ETL Multi-Format Extractor"
    APP_VERSION: str = "3.0.0"

    PROJECT_ROOT: Path = field(default_factory=lambda: Path(__file__).resolve().parent.parent.parent)

    INPUT_DIR: Path = field(default_factory=lambda: Path(__file__).resolve().parent.parent.parent / "data" / "input")
    OUTPUT_DIR: Path = field(default_factory=lambda: Path(__file__).resolve().parent.parent.parent / "data" / "output")
    LOG_DIR: Path = field(default_factory=lambda: Path(__file__).resolve().parent.parent.parent / "logs")
    LOG_FILE: Path = field(default_factory=lambda: Path(__file__).resolve().parent.parent.parent / "logs" / "etl.log")

    SUPPORTED_FORMATS: tuple[str, ...] = (".xlsx", ".csv", ".json", ".xml", ".parquet")

    LOG_LEVEL: int = logging.DEBUG
    LOG_FORMAT: str = "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s"
    LOG_DATE_FORMAT: str = "%Y-%m-%d %H:%M:%S"

    def ensure_directories(self) -> None:
        """Crea los directorios necesarios si no existen."""
        self.INPUT_DIR.mkdir(parents=True, exist_ok=True)
        self.OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        self.LOG_DIR.mkdir(parents=True, exist_ok=True)


settings = Settings()


def setup_logging() -> logging.Logger:
    """Configura y retorna el logger principal."""
    settings.ensure_directories()

    logger = logging.getLogger("etl")
    logger.setLevel(settings.LOG_LEVEL)

    if logger.handlers:
        return logger

    file_handler = logging.FileHandler(settings.LOG_FILE, encoding="utf-8")
    file_handler.setLevel(settings.LOG_LEVEL)
    file_fmt = logging.Formatter(settings.LOG_FORMAT, datefmt=settings.LOG_DATE_FORMAT)
    file_handler.setFormatter(file_fmt)

    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.WARNING)
    console_fmt = logging.Formatter("%(levelname)s: %(message)s")
    console_handler.setFormatter(console_fmt)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger
