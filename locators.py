from selenium.webdriver.common.by import By

class Locators:

    QUESTIONS_IMPORTANT = (By.XPATH,"//div[contains(@class, 'Home_SubHeader') and contains(text(), 'Вопросы о важном')]")

    FAQ_QUESTIONS = (By.XPATH,"//div[@role='button' and @aria-expanded]")

    FAQ_ANSWERS = (By.XPATH,"//div[@class='accordion__panel']")

    FAQ_QUESTION_HOW_MUCH = (By.ID,"accordion_heading-0")

    FAQ_ANSWER_HOW_MUCH = (By.ID, "accordion_panel-0")

    YANDEX_LOGO = (By.XPATH, "//a[contains(@class, 'Header_LogoYandex')]")

    SAMOKAT_LOGO = (By.XPATH, "//a[contains(@class, 'Header_LogoScooter')]")

    ORDER_BUTTON_TOP = (By.XPATH,"//div[contains(@class, 'Header_Nav')]//button[text()='Заказать']")

    ORDER_BUTTON_BOTTOM = (By.XPATH,"//div[contains(@class, 'Home_FinishButton')]//button[text()='Заказать']")

      # Страница оформления заказа
  
    # Имя
    ORDER_NAME = (
        By.XPATH,
        "//input[@placeholder='* Имя']"
    )

    # Фамилия
    ORDER_SURNAME = (
        By.XPATH,
        "//input[@placeholder='* Фамилия']"
    )

    # Адрес
    ORDER_ADDRESS = (
        By.XPATH,
        "//input[@placeholder='* Адрес: куда привезти заказ']"
    )

    # Станция метро
    ORDER_METRO = (
        By.XPATH,
        "//input[@placeholder='* Станция метро']"
    )

    # Телефон
    ORDER_PHONE = (
        By.CSS_SELECTOR,
        "input[placeholder='* Телефон: на него позвонит курьер']"
)

    # Кнопка «Далее»
    ORDER_NEXT = (
        By.XPATH,
        "//button[text()='Далее']"
    )

    ORDER_DATE = (
    By.XPATH,
    "//input[@placeholder='* Когда привезти самокат']"
)

    # Поле «Срок аренды»
    ORDER_RENTAL_PERIOD = (
    By.XPATH,
    "//div[contains(@class, 'Dropdown-control')]"
)

# Вариант срока аренды
    ORDER_RENTAL_OPTION = (
    By.XPATH,
    "//div[contains(@class, 'Dropdown-option') and normalize-space()='{period}']"
)

    # Чёрный цвет
    BLACK_SCOOTER = (
    By.XPATH,
    "//label[@for='black']"
)

# Серый цвет
    GREY_SCOOTER = (
    By.XPATH,
    "//label[@for='grey']"
)  

# Комментарий для курьера
    ORDER_COMMENT = (
    By.XPATH,
    "//input[@placeholder='Комментарий для курьера']"
)

# Кнопка «Заказать»
    ORDER_BUTTON = (
    By.XPATH,
    "//div[contains(@class, 'Order_Buttons')]//button[normalize-space()='Заказать']"
)

# Окно подтверждения заказа
    ORDER_CONFIRMATION = (
    By.XPATH,
    "//div[contains(@class, 'Order_Modal') and contains(., 'Заказ оформлен')]"
)

    # Кнопка «Да» в окне подтверждения
    CONFIRM_ORDER_BUTTON = (
    By.XPATH,
    "//div[contains(@class, 'Order_Modal')]//button[normalize-space()='Да']"
)

# Окно «Заказ оформлен»
    ORDER_SUCCESS = (
    By.XPATH,
    "//div[contains(@class, 'Order_Modal')]"
    "[.//*[contains(text(), 'Заказ оформлен')]]"
)