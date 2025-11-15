from selenium.webdriver.common.by import By


class RedirectLocators:

    SCOOTER_LOGO = (By.XPATH, '//*[@alt="Scooter"]')
    YANDEX_LOGO = (By.XPATH, '//*[@alt="Yandex"]')
    TEXT_ON_ORDER_PAGE = (By.XPATH, '//*[contains(@class,"Order_Header") and text()="Для кого самокат"]')
    TEXT_ON_MAIN_PAGE = (By.XPATH, '//*[contains(@class,"Home_Header")]')
    YANDEX_BUTTON = (By.XPATH, '//*[text()="Найти"]')