import allure

from data.order_data import BOTTOM_BUTTON_CUSTOMER, TOP_BUTTON_CUSTOMER
from pages.main_page import MainPage
from pages.order_page import OrderPage
from pages.rent_page import RentPage
from pages.success_page import SuccessPage


@allure.feature("Заказ самоката")
class TestOrder:

    @allure.title("Проверка заказа самоката через верхнюю кнопку Заказать")
    def test_create_order_top_button(self, driver):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)
        rent_page = RentPage(driver)
        success_page = SuccessPage(driver)

        main_page.open()
        main_page.accept_cookie()
        main_page.click_top_order_button()
        order_page.fill_customer_info(**TOP_BUTTON_CUSTOMER)
        order_page.click_next()
        rent_page.fill_rent_info()
        rent_page.click_order()
        rent_page.confirm_order()

        assert success_page.order_created()

    @allure.title("Проверка заказа самоката через нижнюю кнопку Заказать")
    def test_create_order_bottom_button(self, driver):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)
        rent_page = RentPage(driver)
        success_page = SuccessPage(driver)

        main_page.open()
        main_page.accept_cookie()
        main_page.click_button_order_button()
        order_page.fill_customer_info(**BOTTOM_BUTTON_CUSTOMER)
        order_page.click_next()
        rent_page.fill_rent_info()
        rent_page.click_order()
        rent_page.confirm_order()

        assert success_page.order_created()
