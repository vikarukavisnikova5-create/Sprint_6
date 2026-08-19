# Проверка перехода по логотипам 

from pages.main_page import MainPage
from url import MAIN_URL, DZEN_URL

class TestYandexLogo:

    def test_yandex_logo_opens_dzen(self, driver):
        main_page = MainPage(driver)

        driver.get(MAIN_URL)

        main_page.click_yandex_logo()

        assert DZEN_URL in driver.current_url

    def test_samokat_logo_opens_main_page(self, driver):
     main_page = MainPage(driver)

     driver.get(MAIN_URL)

     main_page.click_samokat_logo()

     assert driver.current_url == MAIN_URL