"""
Configuración central del framework.

Todos los valores que pueden cambiar entre entornos (URLs, timeouts,
modo headless) se definen acá para no repetirlos en tests ni páginas.
Algunos se pueden sobrescribir con variables de entorno (útil en CI).
"""

import os
from pathlib import Path

# -----------------------------------------------------
# RUTAS DEL PROYECTO
# -----------------------------------------------------
RAIZ_PROYECTO = Path(__file__).resolve().parents[1]
CARPETA_DATOS = RAIZ_PROYECTO / "data"
CARPETA_REPORTES = RAIZ_PROYECTO / "reports"
CARPETA_SCREENSHOTS = CARPETA_REPORTES / "screenshots"
CARPETA_LOGS = CARPETA_REPORTES / "logs"

# -----------------------------------------------------
# UI - SAUCEDEMO
# -----------------------------------------------------
URL_UI = os.getenv("URL_UI", "https://www.saucedemo.com/")

# Tiempo máximo (segundos) de las esperas explícitas
TIMEOUT = int(os.getenv("TIMEOUT", "10"))

# HEADLESS=true ejecuta Chrome sin ventana (lo usa GitHub Actions)
HEADLESS = os.getenv("HEADLESS", "false").lower() in ("1", "true", "yes")

# -----------------------------------------------------
# API - JSONPLACEHOLDER
# -----------------------------------------------------
URL_API = os.getenv("URL_API", "https://jsonplaceholder.typicode.com")
TIMEOUT_API = int(os.getenv("TIMEOUT_API", "10"))
