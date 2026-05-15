from selenium.webdriver.remote.webdriver import WebDriver
from .pages.main_page import MainPage
from .pages.locators import MainPageLocators
from .pages.login_page import LoginPage
from pages.product_page import ProductPage


class TestLogimFromMainPage:
    def test_guest_can_got_to_login_page(self, browser: WebDriver):
        page = MainPage(browser)
        page.open()
        page.go_to_login_page()
        login_page = LoginPage(browser)
        login_page.should_be_login_page()

    def test_guest_should_see_login_link(self, browser: WebDriver):
        page = MainPage(browser)
        page.open()
        assert page.is_element_present(*MainPageLocators.LOGIN_LINK)

class TestProductPage:
    """Тесты для страницы товара"""
    
    def test_guest_can_add_product_to_cart(self, browser):
        """Тест: гость может добавить товар в корзину"""
        # URL страницы товара (книга "The Shellcoder's Handbook")
        link = "http://10.11.16.134"
        page = ProductPage(browser, link)
        page.open()
        
        # Проверяем, что есть кнопка добавления в корзину
        page.should_be_add_button()
        
        # Проверяем, что есть название и цена товара
        page.should_be_product_name()
        page.should_be_product_price()
        
        # Получаем название товара ДО добавления в корзину
        product_name = page.get_product_name()
        
        # Добавляем товар в корзину
        page.add_to_cart()
        
        # Проверяем, что появилось сообщение об успешном добавлении
        page.should_be_success_message()
        
        # Проверяем, что в сообщении правильное название товара
        page.should_product_name_in_basket(product_name)