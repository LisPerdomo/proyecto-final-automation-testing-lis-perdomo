
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import StaleElementReferenceException


class CartPage:

    PRODUCT_NAMES = (By.CLASS_NAME, "inventory_item_name")
    CHECKOUT_BUTTON = (By.ID, "checkout")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def obtener_nombres_productos(self):
        """Obtiene los nombres de los productos del carrito."""

        def leer_nombres(driver):
            try:
                productos = driver.find_elements(*self.PRODUCT_NAMES)
                nombres = [producto.text.strip() for producto in productos]

                if nombres and all(nombres):
                    return nombres

                return False

            except StaleElementReferenceException:
                return False

        return self.wait.until(leer_nombres)

    def iniciar_checkout(self):
        """Hace clic en Checkout y espera el formulario de compra."""

        boton = self.wait.until(
            EC.element_to_be_clickable(self.CHECKOUT_BUTTON)
        )

        boton.click()

        self.wait.until(
            EC.url_contains("checkout-step-one.html")
        )
