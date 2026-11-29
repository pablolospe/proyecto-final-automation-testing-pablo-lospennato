"""Pruebas de navegación y verificación del catálogo de productos."""

import pytest

from pages.inventory_page import InventoryPage

pytestmark = pytest.mark.ui


def test_catalogo_elementos_principales(usuario_logueado):
    """El inventario muestra título, productos, menú, filtro y datos del primer producto."""
    inventario = InventoryPage(usuario_logueado)

    assert inventario.obtener_titulo() == "Products"
    assert len(inventario.obtener_productos()) > 0
    assert inventario.menu_visible()
    assert inventario.filtro_visible()

    nombre, precio = inventario.obtener_nombre_y_precio_primer_producto()
    assert nombre != ""
    assert precio.startswith("$")


@pytest.mark.parametrize("criterio, descendente", [("lohi", False), ("hilo", True)])
def test_ordenar_por_precio(usuario_logueado, criterio, descendente):
    """El filtro ordena los productos por precio en el sentido elegido."""
    inventario = InventoryPage(usuario_logueado)
    inventario.ordenar_por(criterio)

    precios = inventario.obtener_precios()
    assert precios == sorted(precios, reverse=descendente)


@pytest.mark.parametrize("criterio, descendente", [("az", False), ("za", True)])
def test_ordenar_por_nombre(usuario_logueado, criterio, descendente):
    """El filtro ordena los productos alfabéticamente."""
    inventario = InventoryPage(usuario_logueado)
    inventario.ordenar_por(criterio)

    nombres = inventario.obtener_nombres()
    assert nombres == sorted(nombres, reverse=descendente)
