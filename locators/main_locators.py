from selenium.webdriver.common.by import By


class MainPageLocators:

    MAIN_QUESTIONS = (By.XPATH, '//*[contains(@class,"Home_SubHeader") and text()="Вопросы о важном"]')
    ACCORDION_HEAD = (By.XPATH, '//*[@id="accordion__heading-{}"]')
    ACCORDION_LAST = (By.XPATH, '//*[@id="accordion__heading-7"]')
    ACCORDION_PANEL = (By.XPATH, '//*[@id="accordion__panel-{}"]/p')