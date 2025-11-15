import allure
from pages.base_page import BasePage
from locators.order_locators import OrderPageLocators
from locators.general_locators import GeneralLocators
from selenium.webdriver.common.keys import Keys


class OrderPage(BasePage):
    
    @allure.step('Заполнение всех полей на первой странице заказа')
    def set_first_page_info(self, data):
        self.send_keys(OrderPageLocators.NAME_INPUT, data['name'])
        self.send_keys(OrderPageLocators.LAST_NAME_INPUT, data['last_name'])
        self.send_keys(OrderPageLocators.ADDRESS_INPUT, data['address'])
        self.send_keys(OrderPageLocators.METRO_INPUT, data['metro'])
        self.click_to_element(OrderPageLocators.STATION_NAME)
        self.send_keys(OrderPageLocators.PHONE_INPUT, data['phone'])
        self.click_to_element(OrderPageLocators.NEXT_BUTTON)

    @allure.step('Заполнение всех полей на второй странице заказа')
    def set_second_page_info(self, data):
        self.send_keys(OrderPageLocators.DATE_INPUT, data['date'])
        self.send_keys(OrderPageLocators.DATE_INPUT, Keys.ENTER)
        self.click_to_element(OrderPageLocators.CHOOSE_PERIOD)
        self.click_to_element(OrderPageLocators.PERIOD_2_DAYS)
        self.click_to_element(OrderPageLocators.GREY_COLOR)
        self.send_keys(OrderPageLocators.COMMENT_INPUT, data['comment'])
        self.click_to_element(GeneralLocators.ORDER_BUTTON_BOTTOM)
        self.click_to_element(OrderPageLocators.YES_BUTTON)
        self.find_element_with_wait(OrderPageLocators.ORDER_DONE_CARD)

    @allure.step('Заполнение двух страниц заказа')
    def set_two_pages_info(self, data):
        self.set_first_page_info(data)
        self.set_second_page_info(data)

    def get_text_final(self):
        return self.get_text(OrderPageLocators.ORDER_DONE_CARD)