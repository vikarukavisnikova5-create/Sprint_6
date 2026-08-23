# Проверка перехода по логотипам 
import allure
from pages.main_page import MainPage
from url import MAIN_URL, DZEN_URL

class TestYandexLogo:

 @allure.title("Проверка перехода на Дзен по логотипу Яндекса")
 def test_yandex_logo_opens_dzen(self, driver):
    main_page = MainPage(driver)

    main_page.open(MAIN_URL)
    main_page.click_yandex_logo()

    assert DZEN_URL in main_page.get_current_url()

 @allure.title("Проверка перехода на главную страницу по логотипу Самоката")
 def test_samokat_logo_opens_main_page(self, driver):
    main_page = MainPage(driver)

    main_page.open(MAIN_URL)
    main_page.click_samokat_logo()

    assert main_page.get_current_url() == MAIN_URL

