import requests

from config.settings import TIMEOUT_API, URL_API
from utils.logger import obtener_logger

logger = obtener_logger("PostsClient")


class PostsClient:
    """Cliente HTTP para los endpoints de JSONPlaceholder."""

    def __init__(self, url_base=URL_API):
        self.url_base = url_base
        self.headers = {"Content-Type": "application/json; charset=UTF-8"}

    def listar_posts(self, userId=None):
        url = f"{self.url_base}/posts"
        params = {"userId": userId} if userId is not None else None
        logger.info("GET %s params=%s", url, params)
        respuesta = requests.get(url, params=params, timeout=TIMEOUT_API)
        logger.info("Status: %s", respuesta.status_code)
        return respuesta

    def obtener_post(self, post_id):
        url = f"{self.url_base}/posts/{post_id}"
        logger.info("GET %s", url)
        respuesta = requests.get(url, timeout=TIMEOUT_API)
        logger.info("Status: %s", respuesta.status_code)
        return respuesta

    def crear_post(self, datos):
        url = f"{self.url_base}/posts"
        logger.info("POST %s", url)
        respuesta = requests.post(url, json=datos, headers=self.headers, timeout=TIMEOUT_API)
        logger.info("Status: %s", respuesta.status_code)
        return respuesta

    def actualizar_post(self, post_id, datos):
        url = f"{self.url_base}/posts/{post_id}"
        logger.info("PUT %s", url)
        respuesta = requests.put(url, json=datos, headers=self.headers, timeout=TIMEOUT_API)
        logger.info("Status: %s", respuesta.status_code)
        return respuesta

    def eliminar_post(self, post_id):
        url = f"{self.url_base}/posts/{post_id}"
        logger.info("DELETE %s", url)
        respuesta = requests.delete(url, timeout=TIMEOUT_API)
        logger.info("Status: %s", respuesta.status_code)
        return respuesta

    def obtener_comentarios_de_post(self, post_id):
        url = f"{self.url_base}/posts/{post_id}/comments"
        logger.info("GET %s", url)
        respuesta = requests.get(url, timeout=TIMEOUT_API)
        logger.info("Status: %s", respuesta.status_code)
        return respuesta

    def obtener_usuario(self, usuario_id):
        url = f"{self.url_base}/users/{usuario_id}"
        logger.info("GET %s", url)
        respuesta = requests.get(url, timeout=TIMEOUT_API)
        logger.info("Status: %s", respuesta.status_code)
        return respuesta
