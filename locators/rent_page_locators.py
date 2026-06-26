from selenium.webdriver.common.by import By


class RentPageLocators:

    DATE_FIELD = (By.XPATH,"//input[@placeholder='* Когда привезти самокат']")

    RENT_PERIOD = (By.CLASS_NAME,"Dropdown-control")

    THREE_DAYS = (By.XPATH,".//div[contains(@class, 'Dropdown-option') and text() = 'трое суток']")

    BLACK_COLOR = (By.ID,"black")

    GREY_COLOR = (By.ID,"grey")

    COMMENT = (By.XPATH,"//input[@placeholder='Комментарий для курьера']")

    ORDER_BUTTON = (By.XPATH,"//button[contains(@class,'Button_Button__ra12g Button_Middle__1CSJM') and text()='Заказать']")

    YES_BUTTON = (By.XPATH,"//button[contains(@class,'Button_Button__ra12g Button_Middle__1CSJM') and text()='Да']")
    