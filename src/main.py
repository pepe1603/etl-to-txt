"""Punto de entrada principal con Typer CLI - ETL Multi-Formato."""

import sys
from pathlib import Path

PROJECT_ROOT = str(Path(__file__).resolve().parent.parent)
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

import typer

from src.config.settings import settings, setup_logging
from src.ui.console import console
from src.ui.screens import (
    show_banner,
    show_instructions,
    show_success,
    show_error,
    show_warning,
    show_info,
    show_file_generated,
    show_step,
    show_process_complete,
    show_error_panel,
    show_config_info,
)
from src.ui.tables import (
    create_columns_table,
    create_file_info_panel,
    create_summary_panel,
    create_validation_table,
    create_formats_table,
)
from src.ui.prompts import (
    prompt_text,
    prompt_confirm,
    prompt_columns,
    prompt_extraction_type,
    prompt_file_selection,
)
from src.processors.validator import find_supported_files, validate_file_list
from src.exporters.txt_exporter import generate_output_filename, build_txt_content, export_txt
from src.core.orchestrator import ETLOrchestrator
from src.core.factory import ReaderFactory

app = typer.Typer(
    name="etl",
    help="ETL Multi-Format Extractor - Herramienta CLI para extracción de datos a TXT.",
    add_completion=False,
)

logger = setup_logging()


@app.command()
def run() -> None:
    """Ejecuta el flujo ETL completo."""
    settings.ensure_directories()
    logger.info("Inicio del proceso ETL.")

    show_banner()
    show_instructions()

    orchestrator = ETLOrchestrator()

    show_step(1, "Detección de archivos")
    with console.status("[bold cyan]Buscando archivos...[/bold cyan]"):
        files = find_supported_files()

    if not files:
        show_error_panel("No se encontraron archivos con formatos soportados.")
        logger.error("Proceso abortado: sin archivos válidos.")
        raise typer.Exit(code=1)

    if len(files) == 1:
        file_info = files[0]
        show_success(f"Archivo encontrado: {file_info.name}")
    else:
        show_info(f"Se encontraron {len(files)} archivo(s)")
        file_names = [f.name for f in files]
        selected_idx = prompt_file_selection(file_names)
        file_info = files[selected_idx]
        show_success(f"Archivo seleccionado: {file_info.name}")

    show_step(2, "Carga del archivo")
    with console.status("[bold cyan]Cargando archivo...[/bold cyan]"):
        df = orchestrator.load_file(file_info)

    column_infos = orchestrator.get_columns()
    console.print(create_file_info_panel(file_info, len(df), len(df.columns)))
    console.print()
    console.print(create_columns_table(column_infos))

    show_step(3, "Selección de columnas")
    col_indices = prompt_columns(len(df.columns))
    selected_df = orchestrator.select_and_extract(col_indices)
    show_success(f"Columnas seleccionadas: {', '.join(orchestrator.selected_columns)}")

    show_step(4, "Tipo de extracción")
    orchestrator.extraction_type = prompt_extraction_type()
    type_names = {1: "Valores originales", 2: "Limpieza básica", 3: "Ambos"}
    show_info(f"Tipo: {type_names[orchestrator.extraction_type]}")

    show_step(5, "Título y descripción")
    orchestrator.title = prompt_text("Ingrese un título")
    orchestrator.description = prompt_text("Ingrese una descripción")

    show_step(6, "Nombre del archivo de salida")
    if prompt_confirm("¿Desea indicar un nombre personalizado?"):
        orchestrator.output_filename = prompt_text("Ingrese el nombre del archivo")
        if orchestrator.output_filename.endswith(".txt"):
            orchestrator.output_filename = orchestrator.output_filename[:-4]
        orchestrator.output_filename += ".txt"
    else:
        orchestrator.output_filename = generate_output_filename(file_info.name)
        show_info(f"Nombre generado: {orchestrator.output_filename}")

    show_step(7, "Procesamiento y exportación")
    with console.status("[bold cyan]Procesando datos...[/bold cyan]"):
        results = orchestrator.process(selected_df)

    summary = orchestrator.build_summary()

    with console.status("[bold cyan]Generando archivo TXT...[/bold cyan]"):
        txt_content = build_txt_content(summary, results)
        output_path = export_txt(txt_content, orchestrator.output_filename)

    show_file_generated(output_path)

    show_step(8, "Resumen")
    console.print(create_summary_panel(summary))
    show_process_complete()

    logger.info("Proceso ETL finalizado correctamente.")


@app.command()
def validate() -> None:
    """Valida archivos en el directorio de entrada."""
    settings.ensure_directories()
    show_banner()

    show_info("Buscando archivos...")
    files = validate_file_list()

    if not files:
        show_warning("No se encontraron archivos en data/input/")
        raise typer.Exit(code=0)

    show_success(f"Se encontraron {len(files)} archivo(s)")
    console.print()
    console.print(create_validation_table(files))


@app.command()
def formats() -> None:
    """Muestra los formatos soportados."""
    show_banner()
    console.print(create_formats_table(settings.SUPPORTED_FORMATS))


@app.command()
def info() -> None:
    """Muestra la configuración actual."""
    show_banner()
    show_config_info()


@app.command()
def version() -> None:
    """Muestra la versión del programa."""
    console.print(f"[bold cyan]{settings.APP_NAME}[/bold cyan] v[cyan]{settings.APP_VERSION}[/cyan]")


if __name__ == "__main__":
    try:
        app()
    except KeyboardInterrupt:
        console.print("\n[yellow]Proceso cancelado por el usuario.[/yellow]")
        logger.info("Proceso cancelado (KeyboardInterrupt).")
        sys.exit(0)
    except Exception as exc:
        show_error_panel(f"Error inesperado: {exc}")
        logger.exception("Error inesperado durante el proceso ETL.")
        sys.exit(1)
