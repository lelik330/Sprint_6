import allure

from datetime import date, timedelta
from pages.base_page import BasePage
from locators.rent_page_locators import RentPageLocators
from selenium.webdriver.common.keys import Keys


class RentPage(BasePage):

    @allure.step("Заполнить данные аренды")
    def fill_rent_info(self):
        tommorow = (date.today() + timedelta(days=1)).strftime("%d.%m.%Y")
        date_field = self.wait_for_visibility(RentPageLocators.DATE_FIELD)
        date_field.send_keys(tommorow)
        date_field.send_keys(Keys.ESCAPE)
        self.click(RentPageLocators.RENT_PERIOD)
        self.click(RentPageLocators.THREE_DAYS)
        self.click(RentPageLocators.BLACK_COLOR)
        self.fill_input(RentPageLocators.COMMENT,"Автотест")

    @allure.step("Нажать Заказать")
    def click_order(self):
        self.click(RentPageLocators.ORDER_BUTTON)

    @allure.step("Подтвердить заказ")
    def confirm_order(self):
        self.click(RentPageLocators.YES_BUTTON)
        