from selenium.webdriver.common.by import By
from tests.pages.base_page import BasePage


class RegisterPage(BasePage):
    NAME_INPUT = (By.ID, "reg-name")
    EMAIL_INPUT = (By.ID, "reg-email")
    MOBILE_INPUT = (By.ID, "reg-mobile")
    PASSWORD_INPUT = (By.ID, "reg-password")
    REGISTER_BTN = (By.ID, "register-btn")
    ERR_EMAIL = (By.ID, "err-email")
    ERR_MOBILE = (By.ID, "err-mobile")

    def open(self, base_url):
        self.driver.get(f"{base_url}/register")

    def register(self, name, email, mobile, password):
        self.type_text(self.NAME_INPUT, name)
        self.type_text(self.EMAIL_INPUT, email)
        self.type_text(self.MOBILE_INPUT, mobile)
        self.type_text(self.PASSWORD_INPUT, password)
        self.click(self.REGISTER_BTN)

    def get_email_error(self):
        return self.get_text(self.ERR_EMAIL)

    def get_mobile_error(self):
        return self.get_text(self.ERR_MOBILE)
