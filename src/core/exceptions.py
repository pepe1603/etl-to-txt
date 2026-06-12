"""Excepciones personalizadas para el proyecto ETL."""


class ETLException(Exception):
    """Excepción base para errores del ETL."""

    def __init__(self, message: str, details: str | None = None):
        self.message = message
        self.details = details
        super().__init__(self.message)


class ReaderException(ETLException):
    """Excepción para errores en lectores de archivos."""
    pass


class UnsupportedFormatException(ReaderException):
    """Excepción cuando el formato no está soportado."""
    pass


class FileReadException(ReaderException):
    """Excepción cuando no se puede leer un archivo."""
    pass


class FileNotFoundException(ReaderException):
    """Excepción cuando no se encuentra el archivo."""
    pass


class ProcessorException(ETLException):
    """Excepción para errores en procesadores."""
    pass


class ExporterException(ETLException):
    """Excepción para errores en exportadores."""
    pass


class ValidationException(ETLException):
    """Excepción para errores de validación."""
    pass
