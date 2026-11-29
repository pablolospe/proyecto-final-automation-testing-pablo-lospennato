"""
Lectura de datos de prueba desde fuentes externas (CSV y JSON).

Los tests usan estas funciones dentro de @pytest.mark.parametrize para
ejecutar el mismo caso con distintos conjuntos de datos.
"""

import csv
import json

import pytest

from config.settings import CARPETA_DATOS


def leer_csv(nombre_archivo: str) -> list[dict]:
    """Lee un CSV de la carpeta data/ y devuelve una lista de diccionarios (una fila = un dict)."""
    ruta = CARPETA_DATOS / nombre_archivo
    with open(ruta, mode="r", newline="", encoding="utf-8") as archivo:
        return list(csv.DictReader(archivo))


def leer_json(nombre_archivo: str):
    """Lee un JSON de la carpeta data/ y devuelve su contenido."""
    ruta = CARPETA_DATOS / nombre_archivo
    with open(ruta, mode="r", encoding="utf-8") as archivo:
        return json.load(archivo)


def usuarios_login(resultado: str) -> list:
    """
    Filtra data/usuarios_login.csv por la columna 'resultado'
    ('exitoso' o 'error') y devuelve casos listos para parametrize.
    El id de cada caso es el usuario (o 'usuario_vacio'), para que el
    reporte y los screenshots tengan nombres cortos y legibles.
    """
    return [
        pytest.param(
            fila["usuario"],
            fila["password"],
            fila["mensaje_esperado"],
            id=f"{fila['usuario'] or 'usuario_vacio'}{'' if fila['password'] else '-password_vacia'}",
        )
        for fila in leer_csv("usuarios_login.csv")
        if fila["resultado"] == resultado
    ]


def datos_checkout(tipo: str) -> list[dict]:
    """Devuelve los datos de checkout 'validos' o 'invalidos' de data/datos_checkout.json."""
    return leer_json("datos_checkout.json")[tipo]
