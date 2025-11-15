import allure
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec


class BasePage():
    
    def __init__(self, driver):
        self.driver = driver
        self.timeout = 5
        self.wait = WebDriverWait(self.driver, self.timeout)

    @allure.step('Открытие страницы')
    def open_url(self, url):
        self.driver.get(url)

    @allure.step('Поиск элемента с ожиданием')
    def find_element_with_wait(self, locator):
        self.wait.until(ec.visibility_of_element_located(locator))
        return self.driver.find_element(*locator)

    @allure.step('Клик на элемент с ожиданием')
    def click_to_element(self, element):
        self.wait.until(ec.element_to_be_clickable(element))
        self.driver.find_element(*element).click()
    
    @allure.step('Заполнение поля текстом')
    def send_keys(self, locator, text):
        self.find_element_with_wait(locator).send_keys(text)

    @allure.step('Извлечение текста из элемента')
    def get_text(self, locator):
        return self.find_element_with_wait(locator).text

    @allure.step('Скрол до элемента')
    def scroll_to_element(self, locator):
        element = self.find_element_with_wait(locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)
        self.find_element_with_wait(locator)

    @allure.step('Форматирование локаторов')
    def format_locators(self, locator_1, num):
        method, locator = locator_1
        locator = locator.format(num)
        return method, locator
    
    @allure.step('Переход на последнюю открытую вкладку в браузере')
    def switch_to_last_window(self):
        self.driver.switch_to.window(self.driver.window_handles[-1])
