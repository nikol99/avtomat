from .base_page import BasePage
from .locators import ProductPageLocators
s

class ProductPage(BasePage):
    def add_to_cart(self) -> None:
        add_button = self.browser.find_element(*ProductPageLocators.ADD_TO_CART_BUTTON)
        add_button.click()

    def should_be_add_button(self) -> None:
        assert self.is_element_present(*ProductPageLocators.ADD_TO_CART_BUTTON), (
            "Кнопка добавления в корзину должна существовать"
        )

    def should_be_success_message(self) -> None:
        assert self.is_element_present(*ProductPageLocators.SUCCESS_MESSAGE), (
            "Сообщение об удачном добавлении предмета в корщину должно существовать"
        )

    def should_be_product_name(self) -> None:
        assert self.is_element_present(*ProductPageLocators.PRODUCT_NAME), (
            "Имя продукта должно существовать"
        )

    def should_be_product_price(self) -> None:
        assert self.is_element_present(*ProductPageLocators.PRODUCT_PRICE), (
            "Цена продукта должна существовать"
        )

    def should_be_basket_product_name(self) -> None:
        assert self.is_element_present(*ProductPageLocators.BASKET_PRODUCT_NAME), (
            "Имя продукта в корзине должно существовать"
        )
