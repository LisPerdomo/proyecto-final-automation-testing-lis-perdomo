
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CheckoutPage:

    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    FINISH_BUTTON = (By.ID, "finish")
    COMPLETE_MESSAGE = (By.CLASS_NAME, "complete-header")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def completar_datos(self, nombre, apellido, codigo_postal):
        """Completa los datos del cliente y avanza al resumen."""

        campo_nombre = self.wait.until(
            EC.element_to_be_clickable(self.FIRST_NAME)
        )
        campo_nombre.clear()
        campo_nombre.send_keys(nombre)

        campo_apellido = self.wait.until(
            EC.element_to_be_clickable(self.LAST_NAME)
        )
        campo_apellido.clear()
        campo_apellido.send_keys(apellido)

        campo_codigo = self.wait.until(
            EC.element_to_be_clickable(self.POSTAL_CODE)
        )
        campo_codigo.clear()
        campo_codigo.send_keys(codigo_postal)

        self.wait.until(
            lambda driver: driver.find_element(
                *self.FIRST_NAME
            ).get_attribute("value") == nombre
        )

        self.wait.until(
            lambda driver: driver.find_element(
                *self.LAST_NAME
            ).get_attribute("value") == apellido
        )

        self.wait.until(
            lambda driver: driver.find_element(
                *self.POSTAL_CODE
            ).get_attribute("value") == codigo_postal
        )

        self.wait.until(
            EC.element_to_be_clickable(self.CONTINUE_BUTTON)
        ).click()

        self.wait.until(
            EC.url_contains("checkout-step-two.html")
        )

    def finalizar_compra(self):
            """Confirma la compra y espera el mensaje de éxito."""

            boton = self.wait.until(
            EC.element_to_be_clickable(self.FINISH_BUTTON)
            )
            boton.click()

            mensaje = self.wait.until(
            EC.visibility_of_element_located(self.COMPLETE_MESSAGE)
            )

            return mensaje.text.strip()

    def obtener_mensaje_confirmacion(self):
        """Obtiene el mensaje de confirmación."""

        return self.wait.until(
            EC.visibility_of_element_located(self.COMPLETE_MESSAGE)
        ).text.strip()
