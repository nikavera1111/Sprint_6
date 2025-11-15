import pytest
import allure
from locators.general_locators import GeneralLocators
from pages.order_page import OrderPage
from data import OrderData


class TestOrderPage:

    @allure.title('Тесты проверки заказа самоката обеих кнопок "Заказать" на главной странице')
    @pytest.mark.parametrize(
            'locator, order_data', 
            [(GeneralLocators.ORDER_BUTTON_TOP, OrderData.order_data_1),
            (GeneralLocators.ORDER_BUTTON_BOTTOM, OrderData.order_data_2)]
                            )
    def test_order(self, driver, locator, order_data):
        order_page = OrderPage(driver)
        order_page.scroll_to_element(locator)
        order_page.click_to_element(locator)
        order_page.set_two_pages_info(order_data)
        order_text = order_page.get_text_final()
        
        assert OrderData.success_order_text in order_text