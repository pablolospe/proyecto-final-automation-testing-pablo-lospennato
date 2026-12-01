from selenium.webdriver.common.by import By

from config.settings import URL_UI
from pages.base_page import BasePage


class LoginPage(BasePage):

    CAMPO_USUARIO = (By.ID, "user-name")
    CAMPO_PASSWORD = (By.ID, "password")
    BOTON_LOGIN = (By.ID, "login-button")
    MENSAJE_ERROR = (By.CSS_SELECTOR, "[data-test='error']")

    def abrir_pagina(self):
        self.abrir(URL_UI)

    def ingresar_usuario(self, usuario):
        self.escribir(self.CAMPO_USUARIO, usuario)

    def ingresar_password(self, password):
        self.escribir(self.CAMPO_PASSWORD, password)

    def hacer_login(self, usuario, password):
        self.logger.info("Login con usuario '%s'", usuario)
        self.ingresar_usuario(usuario)
        self.ingresar_password(password)
        self.click(self.BOTON_LOGIN)

    def obtener_mensaje_error(self):
        return self.obtener_texto(self.MENSAJE_ERROR)

    def hay_error_visible(self):
        return self.esta_visible(self.MENSAJE_ERROR)
