# Проверка обоих кнопок Заказать без самого заказа

from pages.main_page import MainPage
from url import MAIN_URL, ORDER_URL

class TestOrder:

# Кнока "Заказать" в шапке сайта

    def test_order_button_top(self, driver):

        main_page = MainPage(driver)
        driver.get(MAIN_URL)

        main_page.click_order_button_top()

        assert driver.current_url == ORDER_URL

# Кнопка "Заказать" внизу страницы

    def test_order_button_bottom(self, driver):
     main_page = MainPage(driver)

     driver.get(MAIN_URL)

     main_page.scroll_to_order_button_bottom()
     main_page.click_order_button_bottom()

     assert driver.current_url == ORDER_URL