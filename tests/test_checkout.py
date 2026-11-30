
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


def test_completar_compra(driver):

    login = LoginPage(driver)
    login.abrir()
    login.iniciar_sesion("standard_user", "secret_sauce")

    inventario = InventoryPage(driver)
    inventario.agregar_primer_producto()
    inventario.abrir_carrito()

    carrito = CartPage(driver)
    carrito.iniciar_checkout()

    checkout = CheckoutPage(driver)
    checkout.completar_datos(
        "Lis",
        "Perdomo",
        "1000"
    )

    checkout.finalizar_compra()

    assert checkout.obtener_mensaje_confirmacion() == "Thank you for your order!"
