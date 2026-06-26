from selenium.webdriver.common.by import By


class SuccessPageLocators:

    SUCCESS_MODAL = (By.CLASS_NAME,"Order_Modal__YZ-d3")

    SUCCESS_TEXT = (By.XPATH,"//div[contains(text(),'Заказ оформлен')]")

    STATUS_BUTTON = (By.XPATH,"//button[text()='Посмотреть статус']")
    