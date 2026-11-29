"""
Pruebas del flujo completo de compra (E2E).

Datos externos: data/datos_checkout.json
  - 'validos'   -> test_compra_completa
  - 'invalidos' -> test_checkout_datos_incompletos (escenarios negativos)
"""

import pytest

from pages.cart_page import CartPage
from pages.checkout_overview_page import CheckoutOverviewPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from utils.data_loader import datos_checkout

pytestmark = pytest.mark.ui


def _ir_al_checkout_con_un_producto(driver) -> str:
    """Pasos previos comunes: agrega un producto y entra al checkout. Devuelve el nombre del producto."""
    inventario = InventoryPage(driver)
    nombre_producto = inventario.agregar_primer_producto()
    inventario.abrir_carrito()
    CartPage(driver).ir_a_checkout()
    return nombre_producto


@pytest.mark.parametrize(
    "datos",
    datos_checkout("validos"),
    ids=lambda d: f"{d['nombre']}-{d['apellido']}",
)
def test_compra_completa(usuario_logueado, datos):
    """Login -> agregar producto -> carrito -> checkout -> resumen -> confirmación."""
    nombre_producto = _ir_al_checkout_con_un_producto(usuario_logueado)

    checkout = CheckoutPage(usuario_logueado)
    checkout.completar_datos(datos["nombre"], datos["apellido"], datos["codigo_postal"])
    checkout.continuar()

    resumen = CheckoutOverviewPage(usuario_logueado)
    resumen.esperar_url_contiene("checkout-step-two.html")
    assert resumen.obtener_nombres_productos() == [nombre_producto]
    assert resumen.obtener_total().startswith("Total: $")

    resumen.finalizar_compra()
    assert resumen.obtener_confirmacion() == "Thank you for your order!"


@pytest.mark.negativo
@pytest.mark.parametrize(
    "datos",
    datos_checkout("invalidos"),
    ids=lambda d: d["mensaje_esperado"].replace("Error: ", "").replace(" ", "_"),
)
def test_checkout_datos_incompletos(usuario_logueado, datos):
    """Dejar un campo obligatorio vacío muestra el error y no avanza al resumen."""
    _ir_al_checkout_con_un_producto(usuario_logueado)

    checkout = CheckoutPage(usuario_logueado)
    checkout.completar_datos(datos["nombre"], datos["apellido"], datos["codigo_postal"])
    checkout.continuar()

    assert checkout.obtener_mensaje_error() == datos["mensaje_esperado"]
    assert "checkout-step-one.html" in checkout.url_actual()
