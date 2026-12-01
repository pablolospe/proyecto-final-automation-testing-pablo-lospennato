import csv
import json

import pytest

from config.settings import CARPETA_DATOS


def leer_csv(nombre_archivo):
    ruta = CARPETA_DATOS / nombre_archivo
    with open(ruta, mode="r", newline="", encoding="utf-8") as archivo:
        return list(csv.DictReader(archivo))


def leer_json(nombre_archivo):
    ruta = CARPETA_DATOS / nombre_archivo
    with open(ruta, mode="r", encoding="utf-8") as archivo:
        return json.load(archivo)


def usuarios_login(resultado):
    """Filtra usuarios_login.csv por 'exitoso' o 'error' para usar en parametrize."""
    casos = []
    for fila in leer_csv("usuarios_login.csv"):
        if fila["resultado"] != resultado:
            continue

        nombre_id = fila["usuario"] if fila["usuario"] else "usuario_vacio"
        if not fila["password"]:
            nombre_id = f"{nombre_id}-password_vacia"

        casos.append(
            pytest.param(
                fila["usuario"],
                fila["password"],
                fila["mensaje_esperado"],
                id=nombre_id,
            )
        )
    return casos


def datos_checkout(tipo):
    return leer_json("datos_checkout.json")[tipo]
