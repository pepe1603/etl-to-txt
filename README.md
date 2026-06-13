# ETL Multi-Format Extractor v3.1.0

Herramienta CLI profesional para extraer columnas desde múltiples formatos de archivo y exportarlas a TXT formateados.

## Requisitos Previos

### Windows 11

Instalar Python usando winget:

```powershell
winget install 9NQ7512CXL7T
```

O descargar desde [python.org](https://www.python.org/downloads/)

### Linux/Mac

Python 3.11+ generalmente viene preinstalado. Verificar con:

```bash
python3 --version
```

## Formatos Soportados

| Formato | Extensión | Reader |
|---------|-----------|--------|
| Excel | `.xlsx` | ExcelReader |
| CSV | `.csv` | CsvReader |
| JSON | `.json` | JsonReader |
| XML | `.xml` | XmlReader |
| Parquet | `.parquet` | ParquetReader |

## Arquitectura

```
etl-to-txt/
├── data/
│   ├── input/          ← Colocar archivos aquí
│   └── output/         ← Archivos .txt generados
├── logs/
│   └── etl.log
├── src/
│   ├── main.py              ← CLI entry point (Typer)
│   ├── config/
│   │   └── settings.py      ← Configuración global (dataclass)
│   ├── models/
│   │   └── models.py        ← Dataclasses del dominio
│   ├── core/
│   │   ├── orchestrator.py  ← Orquestador del flujo ETL
│   │   ├── factory.py       ← ReaderFactory (patrón Factory)
│   │   └── exceptions.py    ← Excepciones personalizadas
│   ├── readers/
│   │   ├── base_reader.py   ← Interfaz abstracta BaseReader
│   │   ├── excel_reader.py
│   │   ├── csv_reader.py
│   │   ├── json_reader.py
│   │   ├── xml_reader.py
│   │   └── parquet_reader.py
│   ├── processors/
│   │   ├── cleaner.py       ← Limpieza de datos
│   │   ├── selector.py      ← Selección de columnas
│   │   ├── sorter.py        ← Ordenamiento
│   │   └── validator.py     ← Validaciones
│   ├── exporters/
│   │   └── txt_exporter.py  ← Exportador único a TXT
│   └── ui/
│       ├── console.py       ← Rich console
│       ├── styles.py        ← Colores e iconos
│       ├── tables.py        ← Tablas Rich
│       ├── prompts.py       ← Prompts interactivos
│       └── screens.py       ← Pantallas completas
├── tests/
├── requirements.txt
├── README.md
└── .gitignore
```

## Instalación

```bash
python -m venv env
env\Scripts\activate        # Windows
source env/bin/activate     # Linux/Mac
pip install -r requirements.txt
```

## Comandos CLI

```bash
# Ejecutar flujo ETL completo
python src/main.py run

# Validar archivos en data/input/
python src/main.py validate

# Mostrar formatos soportados
python src/main.py formats

# Mostrar configuración
python src/main.py info

# Mostrar versión
python src/main.py version
```

## Flujo ETL

```
Entrada (xlsx/csv/json/xml/parquet)
    ↓
Reader específico (Factory Pattern)
    ↓
pandas.DataFrame
    ↓
Selección de columnas
    ↓
Limpieza opcional
    ↓
Eliminación de duplicados
    ↓
Ordenamiento alfabético
    ↓
Exportación TXT
```

## Extensibilidad

Para agregar un nuevo formato:

1. Crear un nuevo reader en `src/readers/` que herede de `BaseReader`
2. Registrarlo en `ReaderFactory`:

```python
ReaderFactory.register_reader(".sqlite", SqliteReader)
```

No se requiere modificar el flujo ETL ni el exportador.

## Requisitos

- Python 3.11+
- pandas
- openpyxl
- typer
- rich
- pyarrow (para Parquet)
