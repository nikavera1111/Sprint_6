from selenium.webdriver.common.by import By


class OrderPageLocators:

    NAME_INPUT = (By.XPATH, '//*[@placeholder="* Имя"]')
    LAST_NAME_INPUT = (By.XPATH, '//*[@placeholder="* Фамилия"]')
    ADDRESS_INPUT = (By.XPATH, '//*[@placeholder="* Адрес: куда привезти заказ"]')
    METRO_INPUT = (By.XPATH, '//*[@placeholder="* Станция метро"]')
    STATION_NAME = (By.XPATH, '//*[contains(text(), "Сокольники")]')
    PHONE_INPUT = (By.XPATH, '//*[@placeholder="* Телефон: на него позвонит курьер"]')
    NEXT_BUTTON = (By.XPATH, '//*[contains(@class,"Button_Button") and text()="Далее"]')

    DATE_INPUT = (By.XPATH, '//*[@placeholder="* Когда привезти самокат"]')
    CHOOSE_PERIOD = (By.XPATH, '//*[@class="Dropdown-placeholder"]')
    PERIOD_2_DAYS = (By.XPATH, '//*[@class="Dropdown-option" and text()="двое суток"]')
    GREY_COLOR = (By.XPATH, '//*[@id="grey"]')
    COMMENT_INPUT = (By.XPATH, '//*[@placeholder="Комментарий для курьера"]')
    YES_BUTTON = (By.XPATH, '//*[contains(@class,"Button_Button") and text()="Да"]')
    ORDER_DONE_CARD = (By.XPATH, '//*[contains(@class, "Order_ModalHeader")]')