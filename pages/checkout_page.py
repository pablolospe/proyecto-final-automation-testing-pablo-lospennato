"""Page Object del paso 1 del checkout (datos del comprador)."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CheckoutPage(BasePage):

    # -----------------------------------------------------
    # LOCALIZADORES
    # -----------------------------------------------------
    CAMPO_NOMBRE = (By.ID, "first-name")
    CAMPO_APELLIDO = (By.ID, "last-name")
    CAMPO_CODIGO_POSTAL = (By.ID, "postal-code")
    BOTON_CONTINUAR = (By.ID, "continue")
    MENSAJE_ERROR = (By.CSS_SELECTOR, "[data-test='error']")

    # -----------------------------------------------------
    # ACCIONES
    # -----------------------------------------------------

    def completar_datos(self, nombre: str, apellido: str, codigo_postal: str) -> None:
        self.logger.info("Completando checkout: %s %s (%s)", nombre, apellido, codigo_postal)
        self.escribir(self.CAMPO_NOMBRE, nombre)
        self.escribir(self.CAMPO_APELLIDO, apellido)
        self.escribir(self.CAMPO_CODIGO_POSTAL, codigo_postal)

    def continuar(self) -> None:
        self.click(self.BOTON_CONTINUAR)

    def obtener_mensaje_error(self) -> str:
        return self.obtener_texto(self.MENSAJE_ERROR)
