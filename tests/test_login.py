import pytest
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.chrome.options import Options
from pages.login_page import LoginPage



@pytest.mark.parametrize("user,pwd,expected", [
    ("tomsmith", "SuperSecretPassword!", "You logged into a secure area!"),
    ("wrong","wrong","Your username is invalid!"),
    ("", "SuperSecretPassword!", "Your username is invalid!"),
])
def test_login_variants(driver, user, pwd, expected):
    page = LoginPage(driver)
    page.open()
    page.login(user, pwd)
    assert expected in page.get_flash_text()

    

@pytest.fixture(scope="function")
def driver():
    chrome_options = Options()
    chrome_options.add_argument("--headless=new")   # remove this if you want to see the browser
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")

    service = ChromeService(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    driver.set_window_size(1280, 800)
    yield driver
    driver.quit()

def test_login_success(driver):
    page = LoginPage(driver)
    page.open()
    # valid credentials for this demo site
    page.login("tomsmith", "SuperSecretPassword!")
    assert "You logged into a secure area!" in page.get_flash_text()

def test_login_failure(driver):
    page = LoginPage(driver)
    page.open()
    page.login("wrong", "wrong")
    assert "Your username is invalid!" in page.get_flash_text()
