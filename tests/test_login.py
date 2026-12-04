from pages.login_page import LoginPage
from selenium.webdriver.common.by import By
import pytest
from utils.reader import read_users_csv
from utils.logger import logger

#@pytest.mark.flaky(reruns=2,reruns_delay=5)
@pytest.mark.parametrize("data",read_users_csv())
def test_login(driver,data):
    try:
        logger.info("Inicializando prueba de login")
        login_page = LoginPage(driver)

        driver.get("https://www.saucedemo.com/")
        logger.info("Pagina abierta correctamente")

        login_page.login(data["usuario"],data["password"])
        logger.info("Ingreso de credenciales")

        if data["tipo_usuario"] == "user_ok":
            assert "/inventory.html" in driver.current_url
            logger.info("Login exitoso")
        elif data["tipo_usuario"] == "user_error":
            error = driver.find_element(By.CSS_SELECTOR, '[data-test="error"]')
            assert error.is_displayed() 
            logger.info("Prueba de mensaje de error valida")  
    except Exception:
        logger.exception("Error durante la prueba de login")
        raise
