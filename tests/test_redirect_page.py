import allure
from pages.redirect_page import RedirectPage
import urls


class TestRedirect:

    @allure.title('Тест проверки редиректа на главную страницу')
    def test_redirect_main_page(self, driver):
        redirect_page = RedirectPage(driver)
        redirect_page.open_url(urls.url_order_page)
        redirect_page.check_order_page()
        redirect_page.click_to_scooter()

        assert redirect_page.check_main_page()

    @allure.title('Тест проверки редиректа в Дзен по лого Яндекса на другой вкладке')
    def test_redirect_yandex_to_dzen(self, driver):
        redirect_page = RedirectPage(driver)
        redirect_page.click_to_yandex()
        redirect_page.switch_to_last_window()

        assert redirect_page.find_search_button_on_yandex_page()