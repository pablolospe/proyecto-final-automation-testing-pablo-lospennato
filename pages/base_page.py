"""
Clase base de todos los Page Objects.

Centraliza las interacciones con Selenium (esperas explícitas, clicks,
escritura, lectura de texto) para que cada página solo defina sus
localizadores y sus acciones de negocio.
"""

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config.settings import TIMEOUT
from utils.logger import obtener_logger


class BasePage:
    """Métodos comunes reutilizados por todas las páginas."""

    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.wait = WebDriverWait(driver, TIMEOUT)
        self.logger = obtener_logger(self.__class__.__name__)

    # -----------------------------------------------------
    # NAVEGACIÓN
    # -----------------------------------------------------

    def abrir(self, url: str) -> None:
        """Navega a la URL indicada."""
        self.logger.info("Abriendo URL: %s", url)
        self.driver.get(url)

    def url_actual(self) -> str:
        return self.driver.current_url

    def esperar_url_contiene(self, fragmento: str) -> bool:
        """Espera hasta que la URL contenga el fragmento indicado."""
        self.logger.info("Esperando que la URL contenga '%s'", fragmento)
        return self.wait.until(EC.url_contains(fragmento))

    # -----------------------------------------------------
    # BÚSQUEDA DE ELEMENTOS (con espera explícita)
    # -----------------------------------------------------

    def encontrar(self, localizador: tuple) -> WebElement:
        """Devuelve un elemento visible."""
        return self.wait.until(EC.visibility_of_element_located(localizador))

    def encontrar_todos(self, localizador: tuple) -> list[WebElement]:
        """Devuelve todos los elementos presentes que coinciden con el localizador."""
        return self.wait.until(EC.presence_of_all_elements_located(localizador))

    # -----------------------------------------------------
    # ACCIONES
    # -----------------------------------------------------

    def click(self, localizador: tuple) -> None:
        """Espera a que el elemento sea clickeable y hace click."""
        self.logger.info("Click en %s", localizador)
        self.wait.until(EC.element_to_be_clickable(localizador)).click()

    def escribir(self, localizador: tuple, texto: str) -> None:
        """Limpia el campo y escribe el texto."""
        self.logger.info("Escribiendo '%s' en %s", texto, localizador)
        campo = self.encontrar(localizador)
        campo.clear()
        campo.send_keys(texto)

    def obtener_texto(self, localizador: tuple) -> str:
        return self.encontrar(localizador).text

    def esta_visible(self, localizador: tuple, timeout: int = 3) -> bool:
        """Devuelve True si el elemento aparece visible antes del timeout, sin lanzar excepción."""
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(localizador)
            )
            return True
        except TimeoutException:
            return False
