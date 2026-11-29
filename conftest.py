"""
Configuración global de Pytest.

- Fixture `driver`: abre un Chrome nuevo por test (tests independientes).
- Fixture `usuario_logueado`: driver ya logueado en SauceDemo.
- Fixture `posts_client`: cliente de la API de JSONPlaceholder.
- Hook `pytest_runtest_makereport`: si un test de UI falla, toma un
  screenshot, lo guarda en reports/screenshots/ y lo embebe en el reporte HTML.
"""

import pytest
from selenium import webdriver

from api.posts_client import PostsClient
from config.settings import HEADLESS
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.logger import obtener_logger
from utils.screenshot import tomar_screenshot

logger = obtener_logger("conftest")


# =====================================================
# FIXTURES DE UI
# =====================================================

def _opciones_chrome() -> webdriver.ChromeOptions:
    """Opciones de Chrome para ejecuciones estables (local y CI)."""
    opciones = webdriver.ChromeOptions()
    opciones.add_argument("--window-size=1920,1080")
    opciones.add_argument("--incognito")

    # Evita el popup de "contraseña filtrada" de Chrome, que bloquea
    # los clicks después del login en SauceDemo.
    opciones.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
    })

    if HEADLESS:
        opciones.add_argument("--headless=new")
        opciones.add_argument("--no-sandbox")
        opciones.add_argument("--disable-dev-shm-usage")
    return opciones


@pytest.fixture
def driver(request):
    """
    SETUP: abre Chrome (Selenium Manager descarga el driver si hace falta).
    TEARDOWN: cierra el navegador al terminar el test, pase o falle.
    """
    logger.info("=== Iniciando test: %s ===", request.node.name)
    navegador = webdriver.Chrome(options=_opciones_chrome())

    yield navegador

    navegador.quit()
    logger.info("=== Navegador cerrado: %s ===", request.node.name)


@pytest.fixture
def usuario_logueado(driver):
    """Devuelve un driver con sesión iniciada como standard_user, ya en el inventario."""
    login = LoginPage(driver).abrir_pagina()
    login.hacer_login("standard_user", "secret_sauce")
    InventoryPage(driver).esperar_url_contiene("inventory.html")
    return driver


# =====================================================
# FIXTURES DE API
# =====================================================

@pytest.fixture
def posts_client():
    """Cliente HTTP para el recurso /posts de JSONPlaceholder."""
    cliente = PostsClient()
    yield cliente
    cliente.cerrar()


# =====================================================
# SCREENSHOTS AUTOMÁTICOS EN FALLOS
# =====================================================

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Se ejecuta en cada fase del test (setup, call, teardown).
    Si la fase 'call' (el test en sí) falla y el test usa `driver`,
    toma la captura y la adjunta al reporte HTML.
    """
    resultado = yield
    reporte = resultado.get_result()

    if reporte.when != "call" or not reporte.failed:
        return

    navegador = item.funcargs.get("driver")
    if navegador is None:
        return  # test de API: no hay navegador

    logger.error("Test FALLIDO: %s", item.nodeid)
    try:
        ruta = tomar_screenshot(navegador, item.name)
    except Exception as error:  # el navegador puede estar caído
        logger.error("No se pudo tomar el screenshot: %s", error)
        return

    plugin_html = item.config.pluginmanager.getplugin("html")
    if plugin_html is not None:
        extras = getattr(reporte, "extras", [])
        extras.append(plugin_html.extras.png(navegador.get_screenshot_as_base64()))
        extras.append(plugin_html.extras.text(str(ruta), name="Ruta del screenshot"))
        reporte.extras = extras


# =====================================================
# PERSONALIZACIÓN DEL REPORTE HTML
# =====================================================

def pytest_html_report_title(report):
    report.title = "Reporte de Pruebas - Proyecto Final Automation Testing"
