"""Configuración global del proyecto ETL."""

import re
import logging
from pathlib import Path


APP_NAME: str = "ETL Excel Extractor"
APP_VERSION: str = "2.0.0"

PROJECT_ROOT: Path = Path(__file__).resolve().parent.parent.parent

INPUT_DIR: Path = PROJECT_ROOT / "data" / "input"
OUTPUT_DIR: Path = PROJECT_ROOT / "data" / "output"
LOG_DIR: Path = PROJECT_ROOT / "logs"
LOG_FILE: Path = LOG_DIR / "etl.log"

FILENAME_PATTERN: re.Pattern[str] = re.compile(
    r"^[a-zA-Z0-9_-]+_\d{8}_\d{6}\.xlsx$"
)

LOG_LEVEL: int = logging.DEBUG
LOG_FORMAT: str = "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s"
LOG_DATE_FORMAT: str = "%Y-%m-%d %H:%M:%S"


def ensure_directories() -> None:
    """Crea los directorios necesarios si no existen."""
    INPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    LOG_DIR.mkdir(parents=True, exist_ok=True)


def setup_logging() -> logging.Logger:
    """Configura y retorna el logger principal."""
    ensure_directories()

    logger = logging.getLogger("etl")
    logger.setLevel(LOG_LEVEL)

    if logger.handlers:
        return logger

    file_handler = logging.FileHandler(LOG_FILE, encoding="utf-8")
    file_handler.setLevel(LOG_LEVEL)
    file_fmt = logging.Formatter(LOG_FORMAT, datefmt=LOG_DATE_FORMAT)
    file_handler.setFormatter(file_fmt)

    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.WARNING)
    console_fmt = logging.Formatter("%(levelname)s: %(message)s")
    console_handler.setFormatter(console_fmt)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger
