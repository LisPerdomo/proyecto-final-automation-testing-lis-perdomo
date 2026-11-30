
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage


def test_agregar_producto_al_carrito(driver):

    login = LoginPage(driver)
    login.abrir()
    login.iniciar_sesion("standard_user", "secret_sauce")

    inventario = InventoryPage(driver)
    nombre_producto, _ = inventario.obtener_primer_producto()

    inventario.agregar_primer_producto()

    assert inventario.obtener_cantidad_carrito() == "1"

    inventario.abrir_carrito()

    carrito = CartPage(driver)
    productos = carrito.obtener_nombres_productos()

    assert nombre_producto in productos
