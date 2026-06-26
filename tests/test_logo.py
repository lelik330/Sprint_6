import allure

from pages.main_page import MainPage


@allure.feature("Логотипы")
class TestLogo:

    @allure.title("Логотип Самоката открывает главную страницу")
    def test_scooter_logo_redirect(self, driver):
        page = MainPage(driver)
        page.open()
        page.accept_cookie()
        page.click_top_order_button()
        page.click_scooter_logo()

        assert page.is_scooter_url_opened()

    @allure.title("Логотип Яндекса открывает Дзен")
    def test_yandex_logo_redirect(self, driver):
        page = MainPage(driver)
        page.open()
        page.accept_cookie()
        page.click_yandex_logo()
        page.switch_to_yandex_tab()

        assert page.is_yandex_or_dzen_url_opened()
