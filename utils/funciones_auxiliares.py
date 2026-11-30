
import os

from selenium import webdriver
from selenium.webdriver.chrome.options import Options


URL_SAUCEDEMO = "https://www.saucedemo.com/"


def iniciar_navegador():
    """Inicia Chrome y abre SauceDemo."""

    opciones = Options()

    # Desactivar el gestor de contraseñas en el navegador automatizado.
    preferencias = {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False
    }

    opciones.add_experimental_option("prefs", preferencias)
    opciones.add_argument("--disable-save-password-bubble")

    if os.getenv("CI") == "true":
        opciones.add_argument("--headless=new")
        opciones.add_argument("--no-sandbox")
        opciones.add_argument("--disable-dev-shm-usage")
        opciones.add_argument("--window-size=1920,1080")
    else:
        opciones.add_argument("--start-maximized")

    driver = webdriver.Chrome(options=opciones)
    driver.get(URL_SAUCEDEMO)

    return driver


def cerrar_navegador(driver):
    """Cierra el navegador."""

    if driver:
        driver.quit()
