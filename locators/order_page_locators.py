from selenium.webdriver.common.by import By


class OrderPageLocators:

    FIRST_NAME = (By.XPATH,"//input[@placeholder='* Имя']")

    LAST_NAME = (By.XPATH,"//input[@placeholder='* Фамилия']")

    ADDRESS = (By.XPATH,"//input[@placeholder='* Адрес: куда привезти заказ']")

    METRO = (By.XPATH,"//input[@placeholder='* Станция метро']")

    PHONE = (By.XPATH,"//input[@placeholder='* Телефон: на него позвонит курьер']")

    NEXT_BUTTON = (By.XPATH,"//button[text()='Далее']")
    