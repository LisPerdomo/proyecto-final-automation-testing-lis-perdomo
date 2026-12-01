
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class InventoryPage:

    TITLE = (By.CLASS_NAME, "title")
    PRODUCTS = (By.CSS_SELECTOR, ".inventory_item")
    PRODUCT_NAMES = (By.CLASS_NAME, "inventory_item_name")
    PRODUCT_PRICES = (By.CLASS_NAME, "inventory_item_price")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    SORT_CONTAINER = (By.CLASS_NAME, "product_sort_container")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def obtener_titulo(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.TITLE)
        ).text

    def obtener_cantidad_productos(self):
        productos = self.wait.until(
            EC.visibility_of_all_elements_located(self.PRODUCTS)
        )
        return len(productos)

    def obtener_primer_producto(self):
        producto = self.wait.until(
            EC.visibility_of_element_located(self.PRODUCTS)
        )
        nombre = producto.find_element(*self.PRODUCT_NAMES).text
        precio = producto.find_element(*self.PRODUCT_PRICES).text
        return nombre, precio

    def agregar_primer_producto(self):
        producto = self.wait.until(
            EC.visibility_of_element_located(self.PRODUCTS)
        )
        boton = producto.find_element(By.CSS_SELECTOR, "button")
        boton.click()

    def obtener_cantidad_carrito(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.CART_BADGE)
        ).text

    def abrir_carrito(self):
        self.wait.until(
            EC.element_to_be_clickable(self.CART_LINK)
        ).click()

    def menu_visible(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.MENU_BUTTON)
        ).is_displayed()

    def filtro_ordenamiento_visible(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.SORT_CONTAINER)
        ).is_displayed()
