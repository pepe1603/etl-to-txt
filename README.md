# ETL Excel Extractor v2.0

Herramienta CLI moderna para extraer columnas desde archivos Excel (.xlsx) y exportarlas a TXT formateados.

## Características

- CLI elegante con Rich y Typer
- Detección automática del Excel más reciente
- Selección interactiva de columnas
- Limpieza básica de datos
- Exportación a TXT con formato profesional
- Logging completo

## Estructura

```
etl_excel_project/
├── data/
│   ├── input/          ← Colocar archivos .xlsx aquí
│   └── output/         ← Archivos .txt generados
├── logs/
│   └── etl.log
├── src/
│   ├── main.py         ← CLI entry point
│   ├── config/
│   │   └── settings.py
│   ├── core/
│   │   ├── models.py
│   │   ├── excel_reader.py
│   │   ├── data_cleaner.py
│   │   ├── txt_exporter.py
│   │   └── validators.py
│   └── ui/
│       ├── console.py
│       ├── styles.py
│       ├── tables.py
│       ├── prompts.py
│       └── screens.py
├── requirements.txt
└── README.md
```

## Instalación

```bash
python -m venv env
env\Scripts\activate  # Windows
source env/bin/activate  # Linux/Mac
pip install -r requirements.txt
```

## Uso

```bash
# Ejecutar flujo ETL completo
python src/main.py run

# Validar archivos Excel
python src/main.py validate

# Mostrar configuración
python src/main.py info

# Mostrar versión
python src/main.py version
```

## Formato de archivos Excel

Los archivos deben seguir el patrón:

```
nombre_YYYYMMDD_HHMMSS.xlsx
```

Ejemplos:
- `clientes_20250612_143501.xlsx`
- `productos_20250612_153010.xlsx`

## Comandos CLI

### `etl run`
Ejecuta el flujo ETL completo:
1. Detecta el Excel más reciente
2. Muestra columnas disponibles
3. Permite seleccionar columnas
4. Aplica limpieza opcional
5. Exporta a TXT

### `etl validate`
Valida archivos Excel en `data/input/`:
- Verifica formato de nombre
- Muestra metadatos
- Confirma legibilidad

### `etl info`
Muestra configuración actual del sistema.

### `etl version`
Muestra la versión del programa.

## Requisitos

- Python 3.11+
- pandas
- openpyxl
- typer
- rich
