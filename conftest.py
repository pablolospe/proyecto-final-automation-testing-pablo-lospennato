import pytest
from selenium import webdriver

from api.posts_client import PostsClient
from config.settings import HEADLESS
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.logger import obtener_logger
from utils.screenshot import tomar_screenshot

logger = obtener_logger("conftest")


def _opciones_chrome():
    opciones = webdriver.ChromeOptions()
    opciones.add_argument("--window-size=1920,1080")
    opciones.add_argument("--incognito")

    # Desactiva el popup de contraseña filtrada de Chrome en SauceDemo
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
    logger.info("Iniciando test: %s", request.node.name)
    navegador = webdriver.Chrome(options=_opciones_chrome())

    yield navegador

    navegador.quit()
    logger.info("Navegador cerrado: %s", request.node.name)


@pytest.fixture
def usuario_logueado(driver):
    login = LoginPage(driver)
    login.abrir_pagina()
    login.hacer_login("standard_user", "secret_sauce")
    InventoryPage(driver).esperar_url_contiene("inventory.html")
    return driver


@pytest.fixture
def posts_client():
    return PostsClient()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    resultado = yield
    reporte = resultado.get_result()

    if reporte.when != "call" or not reporte.failed:
        return

    navegador = item.funcargs.get("driver")
    if navegador is None:
        return

    logger.error("Test fallido: %s", item.nodeid)
    try:
        ruta = tomar_screenshot(navegador, item.name)
    except Exception as error:
        logger.error("No se pudo tomar el screenshot: %s", error)
        return

    plugin_html = item.config.pluginmanager.getplugin("html")
    if plugin_html is not None:
        extras = getattr(reporte, "extras", [])
        extras.append(plugin_html.extras.png(navegador.get_screenshot_as_base64()))
        extras.append(plugin_html.extras.text(str(ruta), name="Ruta del screenshot"))
        reporte.extras = extras


def pytest_html_report_title(report):
    report.title = "Reporte de Pruebas - Proyecto Final Automation Testing"
