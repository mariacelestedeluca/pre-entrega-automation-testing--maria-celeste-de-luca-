import pytest
from selenium import webdriver

@pytest.fixture
def driver():
    driver = webdriver.Chrome()

    driver.implicitly_wait(10)

    yield driver

    driver.quit()

@pytest.fixture
def base_url():
    return "https://reqres.in/api"

@pytest.fixture
def headers():
    return {"x-api-key": "pub_fe6fef39e2b7dfd487342084edc2d483b1f237824d4e0a060d653a0fd1cc5687"}
