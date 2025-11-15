import allure
from pages.base_page import BasePage
from locators.redirect_locators import RedirectLocators

class RedirectPage(BasePage):


    @allure.step('Проверка открытия страницы заказа')
    def check_order_page(self):
        self.find_element_with_wait(RedirectLocators.TEXT_ON_ORDER_PAGE)

    @allure.step('Проверка открытия главной страницы')
    def check_main_page(self):
        return self.find_element_with_wait(RedirectLocators.TEXT_ON_MAIN_PAGE)

    @allure.step('Клик на Самокат с ожиданием')
    def click_to_scooter(self):
        self.click_to_element(RedirectLocators.SCOOTER_LOGO)

    @allure.step('Клик на Яндекс с ожиданием')
    def click_to_yandex(self):
        self.click_to_element(RedirectLocators.YANDEX_LOGO)

    @allure.step('Поиск кнопки найти в Яндексе')
    def find_search_button_on_yandex_page(self):
        return self.find_element_with_wait(RedirectLocators.YANDEX_BUTTON)