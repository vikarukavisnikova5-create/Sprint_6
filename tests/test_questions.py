from pages.main_page import MainPage
from url import MAIN_URL

# Тесты раздела «Вопросы о важном»
class TestQuestions:

    # Проверяем отображение раздела FAQ
    def test_faq_section(self, driver):
        # Создаём объект главной страницы
        main_page = MainPage(driver)

        # Открываем главную страницу
        driver.get(MAIN_URL)

        # Прокручиваем до раздела FAQ
        faq_section = main_page.scroll_to_faq_section()

        # Проверяем, что раздел отображается
        assert faq_section.is_displayed()

    # Проверяем открытие ответа на первый вопрос
    def test_question_one(self, driver):
        # Создаём объект главной страницы
        main_page = MainPage(driver)

        # Открываем главную страницу
        driver.get(MAIN_URL)

        # Прокручиваем до FAQ
        main_page.scroll_to_faq_section()

        # Нажимаем на первый вопрос
        main_page.click_faq_question(0)

        # Проверяем, что первый ответ открылся
        assert main_page.is_faq_answer_visible(0)

    # Проверяем открытие ответа на второй вопрос
    def test_question_two(self, driver):
    # Создаём объект главной страницы
     main_page = MainPage(driver)

    # Открываем главную страницу
     driver.get(MAIN_URL)

    # Прокручиваем до FAQ
     main_page.scroll_to_faq_section()

    # Нажимаем на второй вопрос
     main_page.click_faq_question(1)

    # Проверяем, что второй ответ открылся
     assert main_page.is_faq_answer_visible(1)

     # Проверяем открытие ответа на третий вопрос
    def test_question_rental_time(self, driver):
    # Создаём объект главной страницы
     main_page = MainPage(driver)

    # Открываем главную страницу
     driver.get(MAIN_URL)

    # Прокручиваем до FAQ
     main_page.scroll_to_faq_section()

    # Нажимаем на третий вопрос
     main_page.click_faq_question(2)

    # Проверяем, что третий ответ открылся
     assert main_page.is_faq_answer_visible(2)

     # Проверяем открытие ответа на четвёртый вопрос
    def test_question_order_today(self, driver):
    # Создаём объект главной страницы
     main_page = MainPage(driver)

    # Открываем главную страницу
     driver.get(MAIN_URL)

    # Прокручиваем до FAQ
     main_page.scroll_to_faq_section()

    # Нажимаем на четвёртый вопрос
     main_page.click_faq_question(3)

    # Проверяем, что четвёртый ответ открылся
     assert main_page.is_faq_answer_visible(3)


     # Проверяем открытие ответа на пятый вопрос
    def test_question_extend_rental(self, driver):
    # Создаём объект главной страницы
     main_page = MainPage(driver)

    # Открываем главную страницу
     driver.get(MAIN_URL)

    # Прокручиваем до FAQ
     main_page.scroll_to_faq_section()

    # Нажимаем на пятый вопрос
     main_page.click_faq_question(4)

    # Проверяем, что пятый ответ открылся
     assert main_page.is_faq_answer_visible(4)

     # Проверяем открытие ответа на шестой вопрос
    def test_question_charger(self, driver):
    # Создаём объект главной страницы
     main_page = MainPage(driver)

    # Открываем главную страницу
     driver.get(MAIN_URL)

    # Прокручиваем до FAQ
     main_page.scroll_to_faq_section()

    # Нажимаем на шестой вопрос
     main_page.click_faq_question(5)
 
    # Проверяем, что шестой ответ открылся
     assert main_page.is_faq_answer_visible(5)

     # Проверяем открытие ответа на седьмой вопрос
    def test_question_charger(self, driver):
    # Создаём объект главной страницы
     main_page = MainPage(driver)

    # Открываем главную страницу
     driver.get(MAIN_URL)

    # Прокручиваем до FAQ
     main_page.scroll_to_faq_section()

    # Нажимаем на шестой вопрос
     main_page.click_faq_question(6)

    # Проверяем, что шестой ответ открылся
     assert main_page.is_faq_answer_visible(6)

     # Проверяем открытие ответа на восьмой вопрос
    def test_question_charger(self, driver):
    # Создаём объект главной страницы
     main_page = MainPage(driver)

    # Открываем главную страницу
     driver.get(MAIN_URL)

    # Прокручиваем до FAQ
     main_page.scroll_to_faq_section()

    # Нажимаем на шестой вопрос
     main_page.click_faq_question(7)

    # Проверяем, что шестой ответ открылся
     assert main_page.is_faq_answer_visible(7)

