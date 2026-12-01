
import requests


BASE_URL = "https://jsonplaceholder.typicode.com"


def test_obtener_publicacion():
    respuesta = requests.get(f"{BASE_URL}/posts/1", timeout=10)

    assert respuesta.status_code == 200

    datos = respuesta.json()

    assert isinstance(datos, dict)
    assert datos["userId"] == 1
    assert datos["id"] == 1
    assert "title" in datos
    assert "body" in datos


def test_obtener_publicacion_inexistente():
    respuesta = requests.get(f"{BASE_URL}/posts/999", timeout=10)

    assert respuesta.status_code == 404


def test_crear_publicacion():
    nueva_publicacion = {
        "title": "Prueba de automatizacion",
        "body": "Publicacion creada desde Pytest",
        "userId": 1
    }

    respuesta = requests.post(
        f"{BASE_URL}/posts",
        json=nueva_publicacion,
        timeout=10
    )

    assert respuesta.status_code == 201

    datos = respuesta.json()

    assert datos["title"] == nueva_publicacion["title"]
    assert datos["body"] == nueva_publicacion["body"]
    assert datos["userId"] == nueva_publicacion["userId"]
    assert "id" in datos


def test_eliminar_publicacion():
    respuesta = requests.delete(
        f"{BASE_URL}/posts/1",
        timeout=10
    )

    assert respuesta.status_code == 200
