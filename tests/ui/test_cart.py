import pytest

from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage


@pytest.mark.ui
def test_agregar_producto_al_carrito(usuario_logueado):
    inventario = InventoryPage(usuario_logueado)
    nombre_producto = inventario.agregar_primer_producto()

    assert inventario.texto_boton_primer_producto() == "Remove"
    assert inventario.obtener_contador_carrito() == 1

    inventario.abrir_carrito()
    carrito = CartPage(usuario_logueado)

    assert carrito.obtener_nombres_productos() == [nombre_producto]


@pytest.mark.ui
def test_remover_producto_del_carrito(usuario_logueado):
    inventario = InventoryPage(usuario_logueado)
    inventario.agregar_primer_producto()
    inventario.abrir_carrito()

    carrito = CartPage(usuario_logueado)
    carrito.remover_primer_producto()

    assert carrito.cantidad_items() == 0
    assert InventoryPage(usuario_logueado).obtener_contador_carrito() == 0
