import os
from pathlib import Path

RAIZ_PROYECTO = Path(__file__).resolve().parents[1]
CARPETA_DATOS = RAIZ_PROYECTO / "data"
CARPETA_REPORTES = RAIZ_PROYECTO / "reports"
CARPETA_SCREENSHOTS = CARPETA_REPORTES / "screenshots"
CARPETA_LOGS = CARPETA_REPORTES / "logs"

# UI - SauceDemo
URL_UI = os.getenv("URL_UI", "https://www.saucedemo.com/")
TIMEOUT = int(os.getenv("TIMEOUT", "10"))
HEADLESS = os.getenv("HEADLESS", "false").lower() in ("1", "true", "yes")

# API - JSONPlaceholder
URL_API = os.getenv("URL_API", "https://jsonplaceholder.typicode.com")
TIMEOUT_API = int(os.getenv("TIMEOUT_API", "10"))
