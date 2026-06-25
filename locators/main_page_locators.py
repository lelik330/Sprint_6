from selenium.webdriver.common.by import By


class MainPageLocators:

    COOKIE_BUTTON = (By.ID,"rcc-confirm-button")

    TOP_ORDER_BUTTON = (By.XPATH,"//div[contains(@class,'Header_Nav')]//button[text()='Заказать']")

    BOTTOM_ORDER_BUTTON = (By.XPATH,"//div[contains(@class,'Home_FinishButton')]//button[text()='Заказать']")

    YANDEX_LOGO = (By.CLASS_NAME,"Header_LogoYandex__3TSOI")

    SCOOTER_LOGO = (By.CLASS_NAME,"Header_LogoScooter__3lsAR")

    FAQ_QUESTION = (By.ID,"accordion__heading-{}")

    FAQ_ANSWER = (By.ID,"accordion__panel-{}")
