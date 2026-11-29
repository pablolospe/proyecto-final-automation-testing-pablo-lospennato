"""
Cliente de API para JSONPlaceholder.

Equivalente al Page Object pero para la API: encapsula las peticiones
HTTP para que los tests solo se ocupen de las validaciones.
Cada petición queda registrada en el log (método, URL, status, tiempo).
"""

import requests

from config.settings import TIMEOUT_API, URL_API
from utils.logger import obtener_logger

logger = obtener_logger("PostsClient")


class PostsClient:

    def __init__(self, url_base: str = URL_API):
        self.url_base = url_base
        # Session reutiliza la conexión entre peticiones del mismo test
        self.sesion = requests.Session()
        self.sesion.headers.update({"Content-Type": "application/json; charset=UTF-8"})

    # -----------------------------------------------------
    # MÉTODO GENÉRICO
    # -----------------------------------------------------

    def _request(self, metodo: str, ruta: str, **kwargs) -> requests.Response:
        url = f"{self.url_base}{ruta}"
        logger.info("%s %s %s", metodo, url, kwargs.get("json", kwargs.get("params", "")))
        respuesta = self.sesion.request(metodo, url, timeout=TIMEOUT_API, **kwargs)
        logger.info(
            "-> %s (%.0f ms)",
            respuesta.status_code,
            respuesta.elapsed.total_seconds() * 1000,
        )
        return respuesta

    # -----------------------------------------------------
    # POSTS
    # -----------------------------------------------------

    def listar_posts(self, **filtros) -> requests.Response:
        """GET /posts (acepta filtros por query string, ej: userId=1)."""
        return self._request("GET", "/posts", params=filtros or None)

    def obtener_post(self, post_id: int) -> requests.Response:
        """GET /posts/{id}"""
        return self._request("GET", f"/posts/{post_id}")

    def crear_post(self, datos: dict) -> requests.Response:
        """POST /posts"""
        return self._request("POST", "/posts", json=datos)

    def actualizar_post(self, post_id: int, datos: dict) -> requests.Response:
        """PUT /posts/{id}"""
        return self._request("PUT", f"/posts/{post_id}", json=datos)

    def eliminar_post(self, post_id: int) -> requests.Response:
        """DELETE /posts/{id}"""
        return self._request("DELETE", f"/posts/{post_id}")

    def obtener_comentarios_de_post(self, post_id: int) -> requests.Response:
        """GET /posts/{id}/comments"""
        return self._request("GET", f"/posts/{post_id}/comments")

    # -----------------------------------------------------
    # USUARIOS
    # -----------------------------------------------------

    def obtener_usuario(self, usuario_id: int) -> requests.Response:
        """GET /users/{id}"""
        return self._request("GET", f"/users/{usuario_id}")

    def cerrar(self) -> None:
        self.sesion.close()
