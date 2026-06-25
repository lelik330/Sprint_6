import allure

from pages.main_page import MainPage
from selenium.webdriver.support.wait import WebDriverWait


@allure.feature("Логотипы")
class TestLogo:

    @allure.title("Логотип Самоката открывает главную страницу")
    def test_scooter_logo_redirect(self,driver):
        page = MainPage(driver)
        page.open()
        page.accept_cookie()
        page.click_top_order_button()
        page.click_scooter_logo()
        assert ("qa-scooter.praktikum-services.ru" in page.get_current_url())

    @allure.title("Логотип Яндекса открывает Дзен")
    def test_yandex_logo_redirect(self,driver):
        page = MainPage(driver)
        page.open()
        page.accept_cookie()
        page.click_yandex_logo()
        WebDriverWait(driver, 10).until(lambda d: len(d.window_handles) == 2)
        driver.switch_to.window(driver.window_handles[1])
        WebDriverWait(driver, 15).until(lambda d: "dzen" in d.current_url.lower() or "ya.ru" in d.current_url.lower())
        assert ("dzen" in driver.current_url.lower() or "ya.ru" in driver.current_url.lower())
        