import allure

from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    @allure.step("Открыть страницу: {url}")
    def open_url(self, url):
        self.driver.get(url)

    @allure.step("Кликнуть по элементу")
    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    @allure.step("Ввести текст: {text}")
    def fill_input(self, locator, text):
        self.wait.until(EC.visibility_of_element_located(locator)).send_keys(text)

    @allure.step("Получить текст элемента")
    def get_text(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator)).text

    @allure.step("Дождаться отображения элемента")
    def wait_for_visibility(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    @allure.step("Дождаться выполнения условия")
    def wait_until(self, condition, timeout=10):
        return WebDriverWait(self.driver, timeout).until(condition)

    @allure.step("Дождаться открытия новой вкладки")
    def wait_for_number_of_tabs(self, number_of_tabs):
        self.wait.until(EC.number_of_windows_to_be(number_of_tabs))

    @allure.step("Прокрутить страницу до элемента")
    def scroll_to_element(self, locator):
        element = self.wait_for_visibility(locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    @allure.step("Получить текущий URL")
    def get_current_url(self):
        return self.driver.current_url

    @allure.step("Получить текущий URL в нижнем регистре")
    def get_current_url_lower(self):
        return self.get_current_url().lower()

    @allure.step("Переключиться на последнюю вкладку")
    def switch_to_last_tab(self):
        self.driver.switch_to.window(self.driver.window_handles[-1])

    @allure.step("Дождаться новой вкладки и переключиться на неё")
    def wait_for_new_tab_and_switch(self):
        self.wait_for_number_of_tabs(2)
        self.switch_to_last_tab()

    @allure.step("Дождаться открытия нужного URL")
    def wait_for_url_contains_any(self, *url_parts):
        self.wait.until(EC.any_of(*(EC.url_contains(url_parts) for url_parts in url_parts)))