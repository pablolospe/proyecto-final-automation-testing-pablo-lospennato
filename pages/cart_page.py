"""Page Object de la página del Carrito."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CartPage(BasePage):

    # -----------------------------------------------------
    # LOCALIZADORES
    # -----------------------------------------------------
    ITEMS_CARRITO = (By.CLASS_NAME, "cart_item")
    NOMBRES_ITEMS = (By.CLASS_NAME, "inventory_item_name")
    BOTON_REMOVER = (By.CSS_SELECTOR, ".cart_item button")
    BOTON_CHECKOUT = (By.ID, "checkout")

    # -----------------------------------------------------
    # ACCIONES
    # -----------------------------------------------------

    def obtener_nombres_productos(self) -> list[str]:
        if not self.esta_visible(self.ITEMS_CARRITO, timeout=2):
            return []
        return [e.text for e in self.encontrar_todos(self.NOMBRES_ITEMS)]

    def cantidad_items(self) -> int:
        return len(self.obtener_nombres_productos())

    def remover_primer_producto(self) -> None:
        self.click(self.BOTON_REMOVER)

    def ir_a_checkout(self) -> None:
        self.click(self.BOTON_CHECKOUT)
        self.esperar_url_contiene("checkout-step-one.html")
