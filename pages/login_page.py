"""Page Object de la página de Login de SauceDemo."""

from selenium.webdriver.common.by import By

from config.settings import URL_UI
from pages.base_page import BasePage


class LoginPage(BasePage):

    # -----------------------------------------------------
    # LOCALIZADORES
    # -----------------------------------------------------
    CAMPO_USUARIO = (By.ID, "user-name")
    CAMPO_PASSWORD = (By.ID, "password")
    BOTON_LOGIN = (By.ID, "login-button")
    MENSAJE_ERROR = (By.CSS_SELECTOR, "[data-test='error']")

    # -----------------------------------------------------
    # ACCIONES
    # -----------------------------------------------------

    def abrir_pagina(self) -> "LoginPage":
        self.abrir(URL_UI)
        return self

    def ingresar_usuario(self, usuario: str) -> None:
        self.escribir(self.CAMPO_USUARIO, usuario)

    def ingresar_password(self, password: str) -> None:
        self.escribir(self.CAMPO_PASSWORD, password)

    def hacer_login(self, usuario: str, password: str) -> None:
        """Completa el formulario y envía el login."""
        self.logger.info("Login con usuario '%s'", usuario)
        self.ingresar_usuario(usuario)
        self.ingresar_password(password)
        self.click(self.BOTON_LOGIN)

    # -----------------------------------------------------
    # VALIDACIONES
    # -----------------------------------------------------

    def obtener_mensaje_error(self) -> str:
        return self.obtener_texto(self.MENSAJE_ERROR)

    def hay_error_visible(self) -> bool:
        return self.esta_visible(self.MENSAJE_ERROR)
