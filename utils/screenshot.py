import re
from datetime import datetime

from config.settings import CARPETA_SCREENSHOTS
from utils.logger import obtener_logger

logger = obtener_logger(__name__)


def _limpiar_nombre(nombre_test):
    nombre = re.sub(r"[^\w\-]+", "_", nombre_test)
    return nombre.strip("_")[:120]


def tomar_screenshot(driver, nombre_test):
    CARPETA_SCREENSHOTS.mkdir(parents=True, exist_ok=True)

    fecha_hora = datetime.now().strftime("%Y%m%d_%H%M%S")
    ruta = CARPETA_SCREENSHOTS / f"{_limpiar_nombre(nombre_test)}_{fecha_hora}.png"

    driver.save_screenshot(str(ruta))
    logger.info("Screenshot guardado en %s", ruta)
    return ruta
