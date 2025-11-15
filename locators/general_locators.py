from selenium.webdriver.common.by import By


class GeneralLocators:
    
    ORDER_BUTTON_TOP = (By.XPATH, '//*[contains(@class,"Button_Button") and text()="Заказать"]')
    ORDER_BUTTON_BOTTOM = (By.XPATH, '//*[contains(@class,"Button_Middle") and text()="Заказать"]')
    APPLY_COOKIES = (By.XPATH, '//*[@id="rcc-confirm-button"]')