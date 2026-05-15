import pytest
from selenium import webdriver
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.chrome.options import Options

URL = "http://10.11.16.134"


@pytest.fixture(scope="session")
def browser():
    options = Options()
    options.add_argument("--start-serialized")
    options.add_argument("--window-size=1920,1080")
    browser = webdriver.Chrome(options=options)
    yield browser
    browser.quit()


@pytest.fixture()
def page_main(browser: WebDriver):
    from pages.main_page import MainPage

    return MainPage(browser, URL)
