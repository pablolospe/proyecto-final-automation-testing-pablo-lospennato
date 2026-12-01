import pytest
from pytest_check import check

from utils.data_loader import leer_json

ESQUEMA_POST = {"userId": int, "id": int, "title": str, "body": str}
DATOS_API = leer_json("api_posts.json")


def validar_esquema(objeto, esquema):
    for campo, tipo in esquema.items():
        assert campo in objeto, f"Falta el campo '{campo}'"
        assert isinstance(objeto[campo], tipo), f"'{campo}' debería ser {tipo.__name__}"


@pytest.mark.api
def test_listar_posts(posts_client):
    respuesta = posts_client.listar_posts()

    assert respuesta.status_code == 200
    assert "application/json" in respuesta.headers["Content-Type"]

    posts = respuesta.json()
    assert isinstance(posts, list)
    assert len(posts) == 100
    for post in posts:
        validar_esquema(post, ESQUEMA_POST)


@pytest.mark.api
@pytest.mark.parametrize("post_id", [1, 50, 100])
def test_obtener_post_por_id(posts_client, post_id):
    respuesta = posts_client.obtener_post(post_id)

    assert respuesta.status_code == 200
    post = respuesta.json()
    validar_esquema(post, ESQUEMA_POST)
    assert post["id"] == post_id


@pytest.mark.api
@pytest.mark.negativo
@pytest.mark.parametrize("post_id", [0, 101, 99999])
def test_obtener_post_inexistente(posts_client, post_id):
    respuesta = posts_client.obtener_post(post_id)

    assert respuesta.status_code == 404
    assert respuesta.json() == {}


@pytest.mark.api
def test_filtrar_posts_por_usuario(posts_client):
    respuesta = posts_client.listar_posts(userId=1)

    assert respuesta.status_code == 200
    posts = respuesta.json()
    assert len(posts) > 0
    for post in posts:
        assert post["userId"] == 1


@pytest.mark.api
@pytest.mark.parametrize("datos", DATOS_API["crear"], ids=lambda d: d["title"])
def test_crear_post(posts_client, datos):
    respuesta = posts_client.crear_post(datos)

    assert respuesta.status_code == 201
    creado = respuesta.json()

    check.equal(creado["title"], datos["title"])
    check.equal(creado["body"], datos["body"])
    check.equal(creado["userId"], datos["userId"])
    check.equal(creado["id"], 101)


@pytest.mark.api
def test_actualizar_post(posts_client):
    datos = DATOS_API["actualizar"]
    respuesta = posts_client.actualizar_post(datos["id"], datos)

    assert respuesta.status_code == 200
    assert respuesta.json() == datos


@pytest.mark.api
def test_eliminar_post(posts_client):
    respuesta = posts_client.eliminar_post(1)

    assert respuesta.status_code == 200
    assert respuesta.json() == {}


@pytest.mark.api
def test_flujo_usuario_posts_comentarios(posts_client):
    # 1. Obtener usuario
    respuesta_usuario = posts_client.obtener_usuario(1)
    assert respuesta_usuario.status_code == 200
    usuario = respuesta_usuario.json()
    assert "id" in usuario
    assert "name" in usuario
    assert "email" in usuario

    # 2. Obtener posts de ese usuario
    respuesta_posts = posts_client.listar_posts(userId=usuario["id"])
    assert respuesta_posts.status_code == 200
    posts = respuesta_posts.json()
    assert len(posts) > 0
    for post in posts:
        assert post["userId"] == usuario["id"]

    # 3. Obtener comentarios del primer post
    primer_post_id = posts[0]["id"]
    respuesta_comentarios = posts_client.obtener_comentarios_de_post(primer_post_id)
    assert respuesta_comentarios.status_code == 200
    comentarios = respuesta_comentarios.json()
    assert len(comentarios) > 0
    for comentario in comentarios:
        assert comentario["postId"] == primer_post_id


@pytest.mark.api
def test_flujo_crear_y_verificar_post(posts_client):
    datos = DATOS_API["crear"][0]

    # 1. Crear post
    respuesta_post = posts_client.crear_post(datos)
    assert respuesta_post.status_code == 201
    creado = respuesta_post.json()
    assert creado["id"] == 101

    # 2. Usar los datos devueltos en un PUT
    datos_modificados = creado.copy()
    datos_modificados["id"] = 1
    datos_modificados["title"] = creado["title"] + " (editado)"

    respuesta_put = posts_client.actualizar_post(1, datos_modificados)
    assert respuesta_put.status_code == 200
    assert respuesta_put.json()["title"] == datos["title"] + " (editado)"

    # 3. JSONPlaceholder no persiste los POST, por eso el GET del id 101 da 404
    respuesta_get = posts_client.obtener_post(creado["id"])
    assert respuesta_get.status_code == 404
