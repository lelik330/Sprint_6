from pages.base_page import BasePage

from locators.success_page_locators import (SuccessPageLocators)


class SuccessPage(BasePage):

    def order_created(self):
        return self.wait_for_visibility(SuccessPageLocators.SUCCESS_MODAL).is_displayed()
    