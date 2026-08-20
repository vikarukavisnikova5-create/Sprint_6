import pytest
import allure

from pages.main_page import MainPage
from url import MAIN_URL
from data import ORDER_DATA

class TestOrder:

    @allure.title("Проверка полного позитивного сценария оформления заказа")
    @pytest.mark.parametrize("order_data", ORDER_DATA)
    def test_fill_order_form(self, driver, order_data):
        main_page = MainPage(driver)

        driver.get(f"{MAIN_URL}order")

        main_page.fill_order_form(
            order_data["name"],
            order_data["surname"],
            order_data["address"],
            order_data["metro"],
            order_data["phone"]
        )

        main_page.click_order_next()

        main_page.select_order_date("26")

        main_page.select_order_date(
        order_data["date"]
        )

        main_page.select_rental_period(
        order_data["rental_period"]
        )

        if order_data["color"] == "black":
         main_page.select_black_scooter()
        else:
         main_page.select_grey_scooter()

        main_page.fill_order_comment(
        order_data["comment"]
        )

        main_page.click_order_button()

        assert main_page.is_order_confirmation_visible()

        main_page.click_confirm_order()

        assert main_page.is_order_success_visible()
