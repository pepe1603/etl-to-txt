"""Punto de entrada principal con Typer CLI."""

import sys
from pathlib import Path

PROJECT_ROOT = str(Path(__file__).resolve().parent.parent)
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

import typer
from rich.status import Status

from src.config.settings import APP_NAME, APP_VERSION, setup_logging, ensure_directories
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
from src.ui.tables import create_columns_table, create_file_info_panel, create_summary_panel, create_validation_table
from src.ui.prompts import prompt_text, prompt_confirm, prompt_columns, prompt_extraction_type
from src.core.excel_reader import find_latest_excel, load_excel, get_column_infos, find_all_excel_files
from src.core.data_cleaner import process_extraction
from src.core.txt_exporter import generate_output_filename, build_txt_content, export_txt
from src.core.models import ProcessSummary

app = typer.Typer(
    name="etl",
    help="ETL Excel Extractor - Herramienta CLI para extracción de datos desde Excel.",
    add_completion=False,
)

logger = setup_logging()


@app.command()
def run() -> None:
    """Ejecuta el flujo ETL completo."""
    ensure_directories()
    logger.info("Inicio del proceso ETL.")

    show_banner()
    show_instructions()

    show_step(1, "Detección de archivo Excel")
    with console.status("[bold cyan]Buscando archivo Excel...[/bold cyan]") as status:
        file_info = find_latest_excel()

    if file_info is None:
        show_error_panel("No se encontró ningún archivo Excel válido.")
        logger.error("Proceso abortado: sin archivo válido.")
        raise typer.Exit(code=1)

    show_success(f"Archivo encontrado: {file_info.name}")

    show_step(2, "Carga del archivo")
    with console.status("[bold cyan]Cargando Excel...[/bold cyan]") as status:
        df = load_excel(file_info)

    if df is None:
        show_error_panel("No se pudo cargar el archivo Excel.")
        logger.error("Proceso abortado: error al cargar.")
        raise typer.Exit(code=1)

    column_infos = get_column_infos(df)
    console.print(create_file_info_panel(file_info, len(df), len(df.columns)))
    console.print()
    console.print(create_columns_table(column_infos))

    show_step(3, "Selección de columnas")
    col_indices = prompt_columns(len(df.columns))
    selected_names = [column_infos[i].name for i in col_indices]
    show_success(f"Columnas seleccionadas: {', '.join(selected_names)}")
    logger.info("Columnas seleccionadas: %s", selected_names)

    show_step(4, "Tipo de extracción")
    extraction_type = prompt_extraction_type()
    type_names = {1: "Valores originales", 2: "Limpieza básica", 3: "Ambos"}
    show_info(f"Tipo: {type_names[extraction_type]}")

    show_step(5, "Título y descripción")
    title = prompt_text("Ingrese un título")
    description = prompt_text("Ingrese una descripción")

    show_step(6, "Nombre del archivo de salida")
    if prompt_confirm("¿Desea indicar un nombre personalizado?"):
        output_filename = prompt_text("Ingrese el nombre del archivo")
        if output_filename.endswith(".txt"):
            output_filename = output_filename[:-4]
    else:
        output_filename = generate_output_filename(file_info.name)
        show_info(f"Nombre generado: {output_filename}.txt")

    show_step(7, "Procesamiento y exportación")
    with console.status("[bold cyan]Procesando datos...[/bold cyan]") as status:
        selected_df = df[[df.columns[i] for i in col_indices]]
        results = process_extraction(selected_df, selected_names, extraction_type)

    summary = ProcessSummary(
        source_file=file_info.name,
        columns_extracted=selected_names,
        extraction_type=extraction_type,
        title=title,
        description=description,
        output_file=f"data/output/{output_filename}.txt",
        results=results,
    )

    with console.status("[bold cyan]Generando archivo TXT...[/bold cyan]") as status:
        txt_content = build_txt_content(summary, results)
        output_path = export_txt(txt_content, output_filename)

    show_file_generated(output_path)

    show_step(8, "Resumen")
    console.print(create_summary_panel(summary))
    show_process_complete()

    logger.info("Proceso ETL finalizado correctamente.")


@app.command()
def validate() -> None:
    """Valida archivos Excel en el directorio de entrada."""
    ensure_directories()
    show_banner()

    show_info("Buscando archivos Excel...")
    files = find_all_excel_files()

    if not files:
        show_warning("No se encontraron archivos .xlsx en data/input/")
        raise typer.Exit(code=0)

    show_success(f"Se encontraron {len(files)} archivo(s)")
    console.print()
    console.print(create_validation_table(files))


@app.command()
def info() -> None:
    """Muestra la configuración actual."""
    show_banner()
    show_config_info()


@app.command()
def version() -> None:
    """Muestra la versión del programa."""
    console.print(f"[bold cyan]{APP_NAME}[/bold cyan] v[cyan]{APP_VERSION}[/cyan]")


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
