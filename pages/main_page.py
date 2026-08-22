from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys

import allure
from pages.base_page import BasePage
from locators import Locators

class MainPage(BasePage):

    @allure.step("Прокрутить страницу до секции «Вопросы о важном»")
    def scroll_to_faq_section(self):
        # Находим секцию «Вопросы о важном»
        faq_section = self.find_element(
            Locators.QUESTIONS_IMPORTANT
        )

        # Прокручиваем страницу до секции FAQ
        self.scroll_to_element(faq_section)

        return faq_section

    @allure.step("Нажать на вопрос FAQ с индексом {index}")
    def click_faq_question(self, index):
        # Находим все вопросы FAQ
        questions = self.find_elements(
            Locators.FAQ_QUESTIONS
        )

        # Выбираем вопрос по индексу
        question = questions[index]

        # Нажимаем на вопрос
        self.click_element(question)

    @allure.step("Проверить, что ответ FAQ с индексом {index} отображается")
    def is_faq_answer_visible(self, index):
    # Находим все ответы FAQ
     answers = self.find_elements(
        Locators.FAQ_ANSWERS
    )

    # Получаем нужный ответ
     answer = answers[index]

    # Проверяем, что ответ не имеет атрибут hidden
     return answer.get_attribute("hidden") is None

    @allure.step("Нажать на логотип Яндекса")
    def click_yandex_logo(self):
     old_window = self.driver.current_window_handle
     old_windows = self.driver.window_handles
     self.driver.find_element(*Locators.YANDEX_LOGO).click()
     WebDriverWait(self.driver, 10).until(
        EC.new_window_is_opened(old_windows)
    )
     new_window = [
        window
        for window in self.driver.window_handles
        if window != old_window
    ][0]
     self.driver.switch_to.window(new_window)
     WebDriverWait(self.driver, 10).until(
        lambda driver: driver.current_url != "about:blank"
    )

    @allure.step("Нажать на логотип Самоката")
    def click_samokat_logo(self):
     self.driver.find_element(*Locators.SAMOKAT_LOGO).click()

    @allure.step("Нажать на кнопку «Заказать» в верхней части страницы")
    def click_order_button_top(self):
     button = self.wait.until(
        EC.element_to_be_clickable(Locators.ORDER_BUTTON_TOP)
    )
     button.click()

    @allure.step("Прокрутить страницу до кнопки «Заказать» внизу")
    def scroll_to_order_button_bottom(self):
     button = self.wait.until(
        EC.presence_of_element_located(Locators.ORDER_BUTTON_BOTTOM)
    )

     self.driver.execute_script(
        "arguments[0].scrollIntoView({block: 'center'});",
        button
    )

    @allure.step("Нажать на кнопку «Заказать» внизу страницы")
    def click_order_button_bottom(self):
     button = self.wait.until(
        EC.element_to_be_clickable(Locators.ORDER_BUTTON_BOTTOM)
    )
     button.click()


    @allure.step("Заполнить поле значением: {value}")
    def fill_field(self, locator, value):
        field = self.wait.until(
            EC.visibility_of_element_located(locator)
        )
        field.clear()
        field.send_keys(value)

    @allure.step("Заполнить имя: {name}")
    def fill_order_name(self, name):
        self.fill_field(Locators.ORDER_NAME, name)

    @allure.step("Заполнить фамилию: {surname}")
    def fill_order_surname(self, surname):
        self.fill_field(Locators.ORDER_SURNAME, surname)

    @allure.step("Заполнить адрес: {address}")
    def fill_order_address(self, address):
        self.fill_field(Locators.ORDER_ADDRESS, address)

    @allure.step("Выбрать станцию метро: {metro}")
    def fill_order_metro(self, metro):
     field = self.wait.until(
        EC.element_to_be_clickable(
            Locators.ORDER_METRO
        )
    )
     field.click()
     field.send_keys(metro)
     option = self.wait.until(
        EC.element_to_be_clickable(
            (
                By.XPATH,
                f"//*[text()='{metro}']"
            )
        )
    )
     option.click()

    @allure.step("Заполнить телефон: {phone}")
    def fill_order_phone(self, phone):
        self.fill_field(
            Locators.ORDER_PHONE,
            phone
        )

    @allure.step("Заполнить первую часть формы заказа")
    def fill_order_form(self, name, surname, address, metro, phone):
        self.fill_order_name(name)
        self.fill_order_surname(surname)
        self.fill_order_address(address)
        self.fill_order_metro(metro)
        self.fill_order_phone(phone)

    @allure.step("Нажать кнопку «Далее»")
    def click_order_next(self):
        self.wait.until(
            EC.element_to_be_clickable(
                Locators.ORDER_NEXT
            )
        ).click()

    @allure.step("Выбрать дату заказа: {day}")
    def select_order_date(self, day):
     self.wait.until(
        EC.element_to_be_clickable(
            Locators.ORDER_DATE
        )
    ).click()

     self.wait.until(
        EC.element_to_be_clickable(
            (
                By.XPATH,
                f"//div[@role='button' and "
                f"contains(@class, 'react-datepicker__day') and "
                f"normalize-space(text())='{day}' and "
                f"not(contains(@class, 'react-datepicker__day--outside-month'))]"
            )
        )
    ).click()

    @allure.step("Открыть список «Срок аренды»")
    def click_rental_period(self):
     self.wait.until(
        EC.element_to_be_clickable(
            Locators.ORDER_RENTAL_PERIOD
        )
    ).click()

    @allure.step("Выбрать срок аренды: {period}")
    def select_rental_period(self, period):
     self.click_rental_period()

     option_locator = (
        By.XPATH,
        f"//div[contains(@class, 'Dropdown-option') "
        f"and normalize-space()='{period}']"
    )

     self.wait.until(
        EC.element_to_be_clickable(option_locator)
    ).click()

    @allure.step("Выбрать чёрный самокат")
    def select_black_scooter(self):
     self.wait.until(
        EC.element_to_be_clickable(
            Locators.BLACK_SCOOTER
        )
    ).click()

    @allure.step("Выбрать серый самокат")
    def select_grey_scooter(self):
     self.wait.until(
        EC.element_to_be_clickable(
            Locators.GREY_SCOOTER
        )
    ).click()

    @allure.step("Заполнить комментарий для курьера: {comment}")
    def fill_order_comment(self, comment):
     field = self.wait.until(
        EC.visibility_of_element_located(
            Locators.ORDER_COMMENT
        )
    )
     field.clear()

     if comment:
        field.send_keys(comment)

    @allure.step("Нажать кнопку «Заказать»")
    def click_order_button(self):
     self.wait.until(
        EC.element_to_be_clickable(
            Locators.ORDER_BUTTON
        )
    ).click()

    @allure.step("Проверить появление окна подтверждения заказа")
    def is_order_confirmation_visible(self):
     return self.wait.until(
        EC.visibility_of_element_located(
            Locators.ORDER_CONFIRMATION
        )
    ).is_displayed()

    @allure.step("Нажать кнопку «Да» для подтверждения заказа")
    def click_confirm_order(self):
     self.wait.until(
        EC.element_to_be_clickable(
            Locators.CONFIRM_ORDER_BUTTON
        )
    ).click()

    @allure.step("Проверить появление сообщения «Заказ оформлен»")
    def is_order_success_visible(self):
     return self.wait.until(
        EC.visibility_of_element_located(
            Locators.ORDER_SUCCESS
        )
    ).is_displayed()