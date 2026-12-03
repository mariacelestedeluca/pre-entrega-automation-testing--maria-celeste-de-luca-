from selenium import webdriver
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage

from utils.reader import read_products_json
from utils.logger import logger

def test_cart(driver):
    try:
        logger.info("Inicializando prueba de carrito")
        login_page = LoginPage(driver)
        inventory_page = InventoryPage(driver)
        cart_page = CartPage(driver)

        driver.get("https://www.saucedemo.com/")
        login_page.login("standard_user","secret_sauce")
        
        producto = read_products_json()[0]
        logger.info("Leyendo primer producto desde JSON")
        inventory_page.agregar_producto(producto["nombre"])
        logger.info("Agregando producto desde JSON al carrito")

        assert inventory_page.obtener_contador_carrito() == "1"
        logger.info("Prueba de contador de carrito validada")

        inventory_page.ir_al_carrito()
        assert cart_page.obtener_nombre_producto() == producto["nombre"]
        logger.info("Prueba del nombre del producto del carrito contra JSON validada")
        assert cart_page.obtener_precio_producto() == producto["precio"]
        logger.info("Prueba del nombre del precio del carrito contra JSON validada")
        
    except Exception:
         logger.info("Error durante prueba de carrito")
         raise