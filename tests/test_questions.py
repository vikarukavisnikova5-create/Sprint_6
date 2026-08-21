import allure
import pytest

from pages.main_page import MainPage
from url import MAIN_URL

# Тесты раздела «Вопросы о важном»
class TestQuestions:

    @allure.title("Проверка отображения раздела «Вопросы о важном»")
    def test_faq_section(self, driver):
        main_page = MainPage(driver)

        main_page.open(MAIN_URL)

        faq_section = main_page.scroll_to_faq_section()

        assert faq_section.is_displayed()

    @pytest.mark.parametrize(
        "question_index",
        [
            0,
            1,
            2,
            3,
            4,
            5,
            6,
            7,
        ]
    )
    @allure.title("Проверка открытия ответа на вопрос №{question_index}")
    def test_faq_questions(self, driver, question_index):
        main_page = MainPage(driver)

        main_page.open(MAIN_URL)

        main_page.scroll_to_faq_section()

        main_page.click_faq_question(question_index)

        assert main_page.is_faq_answer_visible(question_index)



