"""
Captura de pantallas.

Guarda un PNG en reports/screenshots/ con un nombre descriptivo:
    <nombre_del_test>_<AAAAMMDD_HHMMSS>.png
"""

import re
from datetime import datetime
from pathlib import Path

from selenium.webdriver.remote.webdriver import WebDriver

from config.settings import CARPETA_SCREENSHOTS
from utils.logger import obtener_logger

logger = obtener_logger(__name__)


def _limpiar_nombre(nombre_test: str) -> str:
    """
    Convierte el nombre del test en un nombre de archivo válido.
    Ej: 'test_login[standard_user-secret_sauce]' -> 'test_login_standard_user-secret_sauce'
    """
    nombre = re.sub(r"[^\w\-]+", "_", nombre_test)
    return nombre.strip("_")[:120]


def tomar_screenshot(driver: WebDriver, nombre_test: str) -> Path:
    """Toma una captura del navegador y devuelve la ruta del archivo."""
    CARPETA_SCREENSHOTS.mkdir(parents=True, exist_ok=True)

    marca_tiempo = datetime.now().strftime("%Y%m%d_%H%M%S")
    ruta = CARPETA_SCREENSHOTS / f"{_limpiar_nombre(nombre_test)}_{marca_tiempo}.png"

    driver.save_screenshot(str(ruta))
    logger.info("Screenshot guardado: %s", ruta)
    return ruta
