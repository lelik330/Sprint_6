import allure

from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators


class MainPage(BasePage):

    URL = "https://qa-scooter.praktikum-services.ru/"

    @allure.step("Открыть главную страницу")
    def open(self):
        self.driver.get(self.URL)

    @allure.step("Принять cookies")
    def accept_cookie(self):
        self.click(MainPageLocators.COOKIE_BUTTON)

    @allure.step("Нажать верхнюю кнопку Заказать")
    def click_top_order_button(self):
        self.click(MainPageLocators.TOP_ORDER_BUTTON)

    @allure.step("Нажать нижнюю кнопку Заказать")
    def click_bottom_order_button(self):
        self.scroll_to_element(MainPageLocators.BOTTOM_ORDER_BUTTON)
        self.click(MainPageLocators.BOTTOM_ORDER_BUTTON)

    @allure.step("Открыть вопрос FAQ")
    def click_question(self, index):
        locator = (MainPageLocators.FAQ_QUESTION[0],MainPageLocators.FAQ_QUESTION[1].format(index))
        self.scroll_to_element(locator)
        self.click(locator)

    @allure.step("Получить ответ FAQ")
    def get_answer_text(self, index):
        locator = (MainPageLocators.FAQ_ANSWER[0],MainPageLocators.FAQ_ANSWER[1].format(index))
        return self.get_text(locator)

    @allure.step("Нажать логотип Яндекса")
    def click_yandex_logo(self):
        self.click(MainPageLocators.YANDEX_LOGO)

    @allure.step("Нажать логотип Самоката")
    def click_scooter_logo(self):
        self.click(MainPageLocators.SCOOTER_LOGO)
        