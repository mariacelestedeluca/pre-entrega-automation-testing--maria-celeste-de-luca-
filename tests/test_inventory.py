from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
import pytest
from utils.reader import read_products_json
from utils.logger import logger

#@pytest.mark.parametrize("data",read_products_json())
def test_inventory(driver):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)

    driver.get("https://www.saucedemo.com/")
    
    login_page.login("standard_user","secret_sauce")

    productos = inventory_page.obtener_productos()
    logger.info("Inicializando prueba de inventario")

    assert len(productos) > 0

    assert inventory_page.obtener_nombre_primer_producto() == "Sauce Labs Backpack"
    assert inventory_page.obtener_precio_primer_producto() == "$29.99"

    assert inventory_page.menu_visible()
    assert inventory_page.filtro_visible()
