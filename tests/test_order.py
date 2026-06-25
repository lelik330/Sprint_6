import allure
import pytest

from pages.main_page import MainPage
from pages.order_page import OrderPage
from pages.rent_page import RentPage
from pages.success_page import SuccessPage

@allure.feature("Заказ самоката")
class TestOrder:
    @allure.title("Проверка заказа самоката (Кнопка: {button_type}, Пользователь: {name} {surname})")
    @pytest.mark.parametrize(
        "button_type," 
        "name," 
        "surname," 
        "address," 
        "metro," 
        "phone", 
        [
            (
                "top", 
                "Иван", 
                "Иванов", 
                "Москва", 
                "Черкизовская", 
                "89999999999" 
            ),
            (
                "bottom", 
                "Петр", 
                "Петров", 
                "Москва", 
                "Сокольники", 
                "88888888888" 
            )
        ]
    )
    def test_create_order(self,driver,button_type,name,surname,address,metro,phone):

        main_page = MainPage(driver)
        order_page = OrderPage(driver)
        rent_page = RentPage(driver)
        success_page = SuccessPage(driver)

        main_page.open()
        main_page.accept_cookie()

        if button_type == "top":
            main_page.click_top_order_button()
        else:
            main_page.click_bottom_order_button()

        order_page.fill_customer_info(name,surname,address,metro,phone)
        order_page.click_next()
        rent_page.fill_rent_info()
        rent_page.click_order()
        rent_page.confirm_order()
        assert success_page.order_created()
        