import allure

from data.urls import BASE_URL, DZEN_URL_PART, YANDEX_URL_PART
from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage


class MainPage(BasePage):

    @allure.step("Открыть главную страницу")
    def open(self):
        self.open_url(BASE_URL)

    @allure.step("Принять cookies")
    def accept_cookie(self):
        self.click(MainPageLocators.COOKIE_BUTTON)

    @allure.step("Нажать верхнюю кнопку Заказать")
    def click_top_order_button(self):
        self.click(MainPageLocators.TOP_ORDER_BUTTON)

    @allure.step("Нажать нижнюю кнопку Заказать")
    def click_button_order_button(self):
        self.scroll_to_element(MainPageLocators.BUTTON_ORDER_BUTTON)
        self.click(MainPageLocators.BUTTON_ORDER_BUTTON)

    @allure.step("Открыть вопрос FAQ")
    def click_question(self, index):
        locator = (MainPageLocators.FAQ_QUESTION[0], MainPageLocators.FAQ_QUESTION[1].format(index))
        self.scroll_to_element(locator)
        self.click(locator)

    @allure.step("Получить ответ FAQ")
    def get_answer_text(self, index):
        locator = (MainPageLocators.FAQ_ANSWER[0], MainPageLocators.FAQ_ANSWER[1].format(index))
        return self.get_text(locator)

    @allure.step("Нажать логотип Яндекса")
    def click_yandex_logo(self):
        self.click(MainPageLocators.YANDEX_LOGO)

    @allure.step("Нажать логотип Самоката")
    def click_scooter_logo(self):
        self.click(MainPageLocators.SCOOTER_LOGO)

    @allure.step("Проверить, что открыта главная страница Самоката")
    def is_scooter_url_opened(self):
        return BASE_URL in self.get_current_url()

    @allure.step("Переключиться на вкладку Яндекса")
    def switch_to_yandex_tab(self):
        self.wait_for_new_tab_and_switch()
        self.wait_for_url_contains_any(DZEN_URL_PART, YANDEX_URL_PART)

    @allure.step("Проверить открытие Дзена или Яндекса")
    def is_yandex_or_dzen_url_opened(self):
        current_url = self.get_current_url_lower()
        return (DZEN_URL_PART in current_url or YANDEX_URL_PART in current_url)
