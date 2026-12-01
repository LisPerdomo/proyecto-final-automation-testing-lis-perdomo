
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


def test_visualizar_catalogo(driver):

    login = LoginPage(driver)
    login.abrir()
    login.iniciar_sesion("standard_user", "secret_sauce")

    inventario = InventoryPage(driver)

    assert inventario.obtener_titulo() == "Products"
    assert inventario.obtener_cantidad_productos() == 6

    nombre, precio = inventario.obtener_primer_producto()

    assert nombre != ""
    assert precio.startswith("$")
