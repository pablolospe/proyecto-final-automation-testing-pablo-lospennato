"""
Pruebas de API sobre JSONPlaceholder (https://jsonplaceholder.typicode.com).

Cubre GET, POST, PUT y DELETE, escenarios de éxito y de error (404)
y un flujo encadenado donde una petición usa el resultado de otra.

Nota: JSONPlaceholder es una API simulada. Los POST/PUT/DELETE responden
como si funcionaran, pero no persisten los cambios.
"""

import pytest
from pytest_check import check

from utils.data_loader import leer_json

pytestmark = pytest.mark.api

# Estructura esperada de un post: campo -> tipo
ESQUEMA_POST = {"userId": int, "id": int, "title": str, "body": str}
DATOS_API = leer_json("api_posts.json")


def validar_esquema(objeto: dict, esquema: dict) -> None:
    """Verifica que el objeto tenga todas las claves del esquema con el tipo correcto."""
    for campo, tipo in esquema.items():
        assert campo in objeto, f"Falta el campo '{campo}'"
        assert isinstance(objeto[campo], tipo), f"'{campo}' debería ser {tipo.__name__}"


# =====================================================
# GET
# =====================================================

def test_listar_posts(posts_client):
    """GET /posts devuelve 200 y una lista de 100 posts con la estructura correcta."""
    respuesta = posts_client.listar_posts()

    assert respuesta.status_code == 200
    assert "application/json" in respuesta.headers["Content-Type"]

    posts = respuesta.json()
    assert isinstance(posts, list)
    assert len(posts) == 100
    for post in posts:
        validar_esquema(post, ESQUEMA_POST)


@pytest.mark.parametrize("post_id", [1, 50, 100])
def test_obtener_post_por_id(posts_client, post_id):
    """GET /posts/{id} devuelve el post solicitado."""
    respuesta = posts_client.obtener_post(post_id)

    assert respuesta.status_code == 200
    post = respuesta.json()
    validar_esquema(post, ESQUEMA_POST)
    assert post["id"] == post_id


@pytest.mark.negativo
@pytest.mark.parametrize("post_id", [0, 101, 99999])
def test_obtener_post_inexistente(posts_client, post_id):
    """GET /posts/{id} con un id inexistente devuelve 404 y un objeto vacío."""
    respuesta = posts_client.obtener_post(post_id)

    assert respuesta.status_code == 404
    assert respuesta.json() == {}


def test_filtrar_posts_por_usuario(posts_client):
    """GET /posts?userId=1 devuelve solo posts de ese usuario."""
    respuesta = posts_client.listar_posts(userId=1)

    assert respuesta.status_code == 200
    posts = respuesta.json()
    assert len(posts) > 0
    assert all(post["userId"] == 1 for post in posts)


# =====================================================
# POST
# =====================================================

@pytest.mark.parametrize("datos", DATOS_API["crear"], ids=lambda d: d["title"])
def test_crear_post(posts_client, datos):
    """POST /posts devuelve 201, refleja los datos enviados y genera un id nuevo."""
    respuesta = posts_client.crear_post(datos)

    assert respuesta.status_code == 201
    creado = respuesta.json()

    # pytest-check: reporta TODAS las diferencias, no solo la primera
    check.equal(creado["title"], datos["title"])
    check.equal(creado["body"], datos["body"])
    check.equal(creado["userId"], datos["userId"])
    check.equal(creado["id"], 101)


# =====================================================
# PUT
# =====================================================

def test_actualizar_post(posts_client):
    """PUT /posts/1 devuelve 200 con los campos modificados."""
    datos = DATOS_API["actualizar"]
    respuesta = posts_client.actualizar_post(datos["id"], datos)

    assert respuesta.status_code == 200
    actualizado = respuesta.json()
    assert actualizado == datos


# =====================================================
# DELETE
# =====================================================

def test_eliminar_post(posts_client):
    """DELETE /posts/1 devuelve 200 y un cuerpo vacío."""
    respuesta = posts_client.eliminar_post(1)

    assert respuesta.status_code == 200
    assert respuesta.json() == {}


# =====================================================
# ENCADENAMIENTO DE PETICIONES
# =====================================================

def test_flujo_usuario_posts_comentarios(posts_client):
    """
    Flujo encadenado: cada paso usa datos de la respuesta anterior.
      1. GET /users/1                  -> obtengo el id del usuario
      2. GET /posts?userId={id}        -> obtengo sus posts
      3. GET /posts/{id}/comments      -> obtengo los comentarios del primer post
    """
    # 1. Usuario
    respuesta_usuario = posts_client.obtener_usuario(1)
    assert respuesta_usuario.status_code == 200
    usuario = respuesta_usuario.json()
    assert {"id", "name", "email"} <= usuario.keys()

    # 2. Posts del usuario
    respuesta_posts = posts_client.listar_posts(userId=usuario["id"])
    assert respuesta_posts.status_code == 200
    posts = respuesta_posts.json()
    assert len(posts) > 0
    assert all(post["userId"] == usuario["id"] for post in posts)

    # 3. Comentarios del primer post
    primer_post_id = posts[0]["id"]
    respuesta_comentarios = posts_client.obtener_comentarios_de_post(primer_post_id)
    assert respuesta_comentarios.status_code == 200
    comentarios = respuesta_comentarios.json()
    assert len(comentarios) > 0
    assert all(c["postId"] == primer_post_id for c in comentarios)


def test_flujo_crear_y_verificar_post(posts_client):
    """
    Flujo encadenado crear -> usar respuesta:
      1. POST /posts           -> obtengo el id asignado
      2. PUT  /posts/1         -> actualizo usando los datos devueltos por el POST

    Como JSONPlaceholder no persiste datos, el GET del id creado (101)
    devuelve 404; ese comportamiento también se valida y queda documentado.
    """
    datos = DATOS_API["crear"][0]

    # 1. Crear
    creado = posts_client.crear_post(datos).json()
    assert creado["id"] == 101

    # 2. Reutilizar la respuesta del POST en un PUT
    datos_modificados = {**creado, "id": 1, "title": creado["title"] + " (editado)"}
    respuesta_put = posts_client.actualizar_post(1, datos_modificados)
    assert respuesta_put.status_code == 200
    assert respuesta_put.json()["title"] == datos["title"] + " (editado)"

    # 3. Limitación conocida de la API simulada
    assert posts_client.obtener_post(creado["id"]).status_code == 404
