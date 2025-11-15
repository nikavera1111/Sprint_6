import allure
from selenium.webdriver.support import expected_conditions as ec
from pages.base_page import BasePage
from locators.main_locators import MainPageLocators
from locators.general_locators import GeneralLocators


class MainPage(BasePage):

    @allure.step('Принятие кук')
    def click_to_cookies(self):
        self.wait.until(ec.visibility_of_element_located(GeneralLocators.APPLY_COOKIES))
        self.driver.find_element(*GeneralLocators.APPLY_COOKIES).click()


    @allure.step('Скролл главной страницы к последнему вопросу')
    def scroll_to_last_question(self):
        element = self.driver.find_element(*MainPageLocators.ACCORDION_LAST)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)
    
    @allure.step('Клик на вопрос')
    def click_to_question(self, num):
        formated_locator = self.format_locators(MainPageLocators.ACCORDION_HEAD, num)
        self.wait.until(ec.element_to_be_clickable(formated_locator))
        self.click_to_element(formated_locator)

    @allure.step('Получение текста ответа')
    def get_answer_text(self, num):
        formated_locator = self.format_locators(MainPageLocators.ACCORDION_PANEL, num)
        return self.get_text(formated_locator)

    @allure.step('Проверка ответа')
    def check_answer(self, num, my_text):
        text = self.get_answer_text(num)
        return text == my_text
    
