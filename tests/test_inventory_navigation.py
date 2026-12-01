from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


def test_elementos_navegacion_catalogo(driver):

    login = LoginPage(driver)
    login.abrir()
    login.iniciar_sesion("standard_user", "secret_sauce")

    inventario = InventoryPage(driver)

    assert inventario.obtener_titulo() == "Products"
    assert inventario.menu_visible()
    assert inventario.filtro_ordenamiento_visible()