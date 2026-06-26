import allure

from pages.base_page import BasePage
from locators.order_page_locators import (OrderPageLocators)


class OrderPage(BasePage):

    @allure.step("Заполнить данные клиента")
    def fill_customer_info(self,name,surname,address,metro,phone):
        self.fill_input(OrderPageLocators.FIRST_NAME,name)
        self.fill_input(OrderPageLocators.LAST_NAME,surname)
        self.fill_input(OrderPageLocators.ADDRESS,address)
        self.fill_input(OrderPageLocators.METRO,metro)
        self.click((OrderPageLocators.METRO[0],f"//div[text()='{metro}']"))
        self.fill_input(OrderPageLocators.PHONE,phone)

    @allure.step("Перейти к аренде")
    def click_next(self):
        self.click(OrderPageLocators.NEXT_BUTTON)
        