import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.data_loader import usuarios_login


@pytest.mark.ui
@pytest.mark.parametrize("usuario, password, titulo_esperado", usuarios_login("exitoso"))
def test_login_exitoso(driver, usuario, password, titulo_esperado):
    login = LoginPage(driver)
    login.abrir_pagina()
    login.hacer_login(usuario, password)

    inventario = InventoryPage(driver)
    inventario.esperar_url_contiene("inventory.html")

    assert "inventory.html" in inventario.url_actual()
    assert inventario.obtener_titulo() == titulo_esperado
    assert inventario.obtener_logo() == "Swag Labs"


@pytest.mark.ui
@pytest.mark.negativo
@pytest.mark.parametrize("usuario, password, mensaje_esperado", usuarios_login("error"))
def test_login_fallido(driver, usuario, password, mensaje_esperado):
    login = LoginPage(driver)
    login.abrir_pagina()
    login.hacer_login(usuario, password)

    assert login.hay_error_visible(), "No se mostró el mensaje de error"
    assert login.obtener_mensaje_error() == mensaje_esperado
    assert "inventory.html" not in login.url_actual()
