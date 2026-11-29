"""
Logger del framework.

Devuelve loggers estándar de Python. La salida (formato, nivel y archivo
reports/logs/ejecucion.log) se configura en pytest.ini, así que los
mensajes quedan:
  - en el archivo de log persistente, y
  - adjuntos a cada test dentro del reporte HTML.
"""

import logging


def obtener_logger(nombre: str) -> logging.Logger:
    """Devuelve un logger con el nombre del módulo que lo pide."""
    return logging.getLogger(nombre)
