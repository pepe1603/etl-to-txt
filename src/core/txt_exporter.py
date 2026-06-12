"""Módulo para exportación de datos a TXT."""

import logging
from datetime import datetime
from pathlib import Path

from src.config.settings import OUTPUT_DIR
from src.core.models import ProcessSummary, ExtractionResult
from src.core.validators import parse_filename

logger = logging.getLogger("etl")


def generate_output_filename(source_filename: str) -> str:
    """Genera un nombre automático para el archivo de salida."""
    parsed = parse_filename(source_filename)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    if parsed:
        return f"{parsed['base']}_extraido_{timestamp}.txt"

    stem = Path(source_filename).stem
    return f"{stem}_extraido_{timestamp}.txt"


def build_txt_content(
    summary: ProcessSummary,
    results: dict[str, ExtractionResult],
) -> str:
    """Construye el contenido del archivo TXT."""
    lines: list[str] = []

    lines.append("=" * 40)
    lines.append(f"Título: {summary.title}")
    lines.append("")
    lines.append("Descripción:")
    lines.append(summary.description)
    lines.append("")
    lines.append("=" * 40)
    lines.append("")

    for col_name, result in results.items():
        if len(results) > 1:
            lines.append(f"--- Columna: {col_name} ---")
            lines.append("")

        for i, val in enumerate(result.final_data, start=1):
            lines.append(f"{i}. {val}")

        lines.append("")

    return "\n".join(lines)


def export_txt(content: str, filename: str) -> Path:
    """Escribe el contenido en un archivo TXT."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    if not filename.endswith(".txt"):
        filename = f"{filename}.txt"

    filepath = OUTPUT_DIR / filename
    filepath.write_text(content, encoding="utf-8")

    logger.info("Archivo exportado: %s", filepath)
    return filepath
