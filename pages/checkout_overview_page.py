"""Page Object del paso 2 del checkout (resumen) y de la confirmación de compra."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CheckoutOverviewPage(BasePage):

    # -----------------------------------------------------
    # LOCALIZADORES
    # -----------------------------------------------------
    NOMBRES_ITEMS = (By.CLASS_NAME, "inventory_item_name")
    TOTAL = (By.CLASS_NAME, "summary_total_label")
    BOTON_FINALIZAR = (By.ID, "finish")
    MENSAJE_CONFIRMACION = (By.CLASS_NAME, "complete-header")

    # -----------------------------------------------------
    # ACCIONES
    # -----------------------------------------------------

    def obtener_nombres_productos(self) -> list[str]:
        return [e.text for e in self.encontrar_todos(self.NOMBRES_ITEMS)]

    def obtener_total(self) -> str:
        return self.obtener_texto(self.TOTAL)

    def finalizar_compra(self) -> None:
        self.click(self.BOTON_FINALIZAR)
        self.esperar_url_contiene("checkout-complete.html")

    def obtener_confirmacion(self) -> str:
        return self.obtener_texto(self.MENSAJE_CONFIRMACION)
