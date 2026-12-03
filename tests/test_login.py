from pages.login_page import LoginPage
from selenium.webdriver.common.by import By
import pytest
from utils.reader import read_users_csv


@pytest.mark.parametrize("data",read_users_csv())
def test_login(driver,data):
    login_page = LoginPage(driver)

    driver.get("https://www.saucedemo.com/")

    login_page.login(data["usuario"],data["password"])

    if data["tipo_usuario"] == "user_ok":
        assert "/inventory.html" in driver.current_url
    elif data["tipo_usuario"] == "user_error":
        error = driver.find_element(By.CSS_SELECTOR, '[data-test="error"]')
        assert error.is_displayed()   


"""
def test_login_vacio(driver):
    login_page = LoginPage(driver)

    driver.get("https://www.saucedemo.com/")
    
    login_page.login("","")

    error = driver.find_element(By.CSS_SELECTOR, '[data-test="error"]')
    assert error.is_displayed()
"""