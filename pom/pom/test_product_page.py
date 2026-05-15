from pages.product_page import ProductPage

def test_guest_can_add_product_to_cart(browser):
    link = "http://10.11.18.78/ru/catalogue/the-shellcoders-handbook_209/"

    page = ProductPage(browser, link)
    page.open()