"""
Pruebas de Login.

Datos externos: data/usuarios_login.csv
  - filas con resultado='exitoso' -> test_login_exitoso
  - filas con resultado='error'   -> test_login_fallido (escenarios negativos)
"""

import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.data_loader import usuarios_login

pytestmark = pytest.mark.ui


@pytest.mark.parametrize("usuario, password, titulo_esperado", usuarios_login("exitoso"))
def test_login_exitoso(driver, usuario, password, titulo_esperado):
    """Credenciales válidas redirigen al inventario y muestran el catálogo."""
    LoginPage(driver).abrir_pagina().hacer_login(usuario, password)

    inventario = InventoryPage(driver)
    inventario.esperar_url_contiene("inventory.html")

    assert "inventory.html" in inventario.url_actual()
    assert inventario.obtener_titulo() == titulo_esperado
    assert inventario.obtener_logo() == "Swag Labs"


@pytest.mark.negativo
@pytest.mark.parametrize("usuario, password, mensaje_esperado", usuarios_login("error"))
def test_login_fallido(driver, usuario, password, mensaje_esperado):
    """Credenciales inválidas, usuario bloqueado o campos vacíos muestran el error correcto."""
    login = LoginPage(driver).abrir_pagina()
    login.hacer_login(usuario, password)

    assert login.hay_error_visible(), "No se mostró el mensaje de error"
    assert login.obtener_mensaje_error() == mensaje_esperado
    assert "inventory.html" not in login.url_actual()
