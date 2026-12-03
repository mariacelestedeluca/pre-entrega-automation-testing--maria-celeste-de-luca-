from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
import pytest
from utils.reader import read_products_json
from utils.logger import logger


def test_inventory(driver):
    try:
        logger.info("Inicializando prueba de inventario")
        login_page = LoginPage(driver)
        inventory_page = InventoryPage(driver)

        logger.info("Ingresando a la pagina web")
        driver.get("https://www.saucedemo.com/")

        logger.info("Ingresando credenciales")
        login_page.login("standard_user","secret_sauce")


        productos = inventory_page.obtener_productos()
        logger.info("Productos de la pagina web capturados")
        assert len(productos) > 0
        logger.info("Prueba cantidad de productos validada ")

        assert inventory_page.obtener_nombre_primer_producto() == "Sauce Labs Backpack"
        assert inventory_page.obtener_precio_primer_producto() == "$29.99"
        logger.info("Prueba de la integridad de los productos validada")

        assert inventory_page.menu_visible()
        logger.info("Prueba de visibilidad del menu validada")
        assert inventory_page.filtro_visible()
        logger.info("Prueba de visibilidad del filtro validada")

    except Exception:
        logger.info("Error durante prueba de inventario")
        raise