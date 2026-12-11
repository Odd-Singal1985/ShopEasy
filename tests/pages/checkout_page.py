from selenium.webdriver.common.by import By
from tests.pages.base_page import BasePage


class CheckoutPage(BasePage):
    NAME_INPUT = (By.ID, "checkout-name")
    ADDRESS_INPUT = (By.ID, "checkout-address")
    MOBILE_INPUT = (By.ID, "checkout-mobile")
    PLACE_ORDER_BTN = (By.ID, "place-order-btn")
    ORDER_SUCCESS_MSG = (By.ID, "order-success-msg")
    ORDER_ID = (By.ID, "order-id")

    def place_order(self, full_name, address, mobile):
        self.type_text(self.NAME_INPUT, full_name)
        self.type_text(self.ADDRESS_INPUT, address)
        self.type_text(self.MOBILE_INPUT, mobile)
        self.click(self.PLACE_ORDER_BTN)

    def get_success_message(self):
        return self.get_text(self.ORDER_SUCCESS_MSG)

    def get_order_id(self):
        return self.get_text(self.ORDER_ID)
