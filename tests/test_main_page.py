import pytest
import allure
from pages.main_page import MainPage
from data import AnswerData


class TestMainPage:

    @allure.title('Тесты проверки ответов на главной странице')
    @pytest.mark.parametrize(
        'number', [0, 1, 2, 3, 4, 5, 6, 7]
                            )
    def test_questions(self, driver, number):
        main_page = MainPage(driver)
        main_page.click_to_cookies()
        main_page.scroll_to_last_question()
        main_page.click_to_question(number)
        main_page.get_answer_text(number)
        
        assert main_page.check_answer(number, AnswerData.answer_data[number])