"""Page Object de la página de Inventario (catálogo de productos)."""

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage


class InventoryPage(BasePage):

    # -----------------------------------------------------
    # LOCALIZADORES
    # -----------------------------------------------------
    LOGO = (By.CLASS_NAME, "app_logo")
    TITULO = (By.CLASS_NAME, "title")
    PRODUCTOS = (By.CLASS_NAME, "inventory_item")
    NOMBRES_PRODUCTOS = (By.CLASS_NAME, "inventory_item_name")
    PRECIOS_PRODUCTOS = (By.CLASS_NAME, "inventory_item_price")
    BOTON_MENU = (By.ID, "react-burger-menu-btn")
    FILTRO_ORDEN = (By.CLASS_NAME, "product_sort_container")
    BADGE_CARRITO = (By.CLASS_NAME, "shopping_cart_badge")
    LINK_CARRITO = (By.CLASS_NAME, "shopping_cart_link")

    # Localizadores relativos (se buscan dentro de un producto)
    NOMBRE_EN_PRODUCTO = (By.CLASS_NAME, "inventory_item_name")
    PRECIO_EN_PRODUCTO = (By.CLASS_NAME, "inventory_item_price")
    BOTON_EN_PRODUCTO = (By.TAG_NAME, "button")

    # -----------------------------------------------------
    # INFORMACIÓN DE LA PÁGINA
    # -----------------------------------------------------

    def obtener_titulo(self) -> str:
        return self.obtener_texto(self.TITULO)

    def obtener_logo(self) -> str:
        return self.obtener_texto(self.LOGO)

    def menu_visible(self) -> bool:
        return self.esta_visible(self.BOTON_MENU)

    def filtro_visible(self) -> bool:
        return self.esta_visible(self.FILTRO_ORDEN)

    # -----------------------------------------------------
    # PRODUCTOS
    # -----------------------------------------------------

    def obtener_productos(self):
        return self.encontrar_todos(self.PRODUCTOS)

    def obtener_nombres(self) -> list[str]:
        return [e.text for e in self.encontrar_todos(self.NOMBRES_PRODUCTOS)]

    def obtener_precios(self) -> list[float]:
        """Devuelve los precios como números (sin el signo $)."""
        return [
            float(e.text.replace("$", ""))
            for e in self.encontrar_todos(self.PRECIOS_PRODUCTOS)
        ]

    def obtener_nombre_y_precio_primer_producto(self) -> tuple[str, str]:
        primero = self.obtener_productos()[0]
        nombre = primero.find_element(*self.NOMBRE_EN_PRODUCTO).text
        precio = primero.find_element(*self.PRECIO_EN_PRODUCTO).text
        return nombre, precio

    def ordenar_por(self, valor: str) -> None:
        """
        Ordena el catálogo. Valores válidos:
        'az', 'za', 'lohi' (precio menor a mayor), 'hilo' (precio mayor a menor).
        """
        self.logger.info("Ordenando productos por '%s'", valor)
        Select(self.encontrar(self.FILTRO_ORDEN)).select_by_value(valor)

    # -----------------------------------------------------
    # CARRITO
    # -----------------------------------------------------

    def agregar_primer_producto(self) -> str:
        """Agrega el primer producto al carrito y devuelve su nombre."""
        primero = self.obtener_productos()[0]
        nombre = primero.find_element(*self.NOMBRE_EN_PRODUCTO).text
        self.logger.info("Agregando al carrito: %s", nombre)
        primero.find_element(*self.BOTON_EN_PRODUCTO).click()
        return nombre

    def texto_boton_primer_producto(self) -> str:
        return self.obtener_productos()[0].find_element(*self.BOTON_EN_PRODUCTO).text

    def obtener_contador_carrito(self) -> int:
        """Devuelve la cantidad del badge del carrito (0 si no hay badge)."""
        if not self.esta_visible(self.BADGE_CARRITO, timeout=1):
            return 0
        return int(self.obtener_texto(self.BADGE_CARRITO))

    def abrir_carrito(self) -> None:
        self.click(self.LINK_CARRITO)
        self.esperar_url_contiene("cart.html")
