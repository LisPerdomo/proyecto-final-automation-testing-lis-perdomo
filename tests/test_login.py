
import json
from pathlib import Path

import pytest

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


RUTA_DATOS = Path(__file__).resolve().parents[1] / "datos" / "usuarios.json"

with open(RUTA_DATOS, encoding="utf-8") as archivo:
    usuarios = json.load(archivo)


@pytest.mark.parametrize("datos_usuario", usuarios)
def test_inicio_sesion(driver, datos_usuario):

    login = LoginPage(driver)
    login.abrir()

    login.iniciar_sesion(
        datos_usuario["usuario"],
        datos_usuario["contrasena"]
    )

    if datos_usuario["resultado_esperado"] == "exito":
        inventario = InventoryPage(driver)
        assert "/inventory.html" in driver.current_url
        assert inventario.obtener_titulo() == "Products"

    else:
        mensaje = login.obtener_mensaje_error()
        assert "Username and password do not match" in mensaje
