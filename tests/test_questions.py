import allure
import pytest

from pages.main_page import MainPage
from data.data import FAQ_DATA

@allure.feature("FAQ")
class TestQuestions:

    @allure.title("Проверка ответа FAQ №{question_id}")
    @pytest.mark.parametrize("question_id, expected_text",FAQ_DATA)
    def test_faq_answers(self,driver,question_id,expected_text):

        page = MainPage(driver)
        page.open()
        page.accept_cookie()
        page.click_question(question_id)
        actual_text = page.get_answer_text(question_id)
        assert expected_text in actual_text
        