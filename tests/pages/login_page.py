from selenium.webdriver.common.by import By
from tests.pages.base_page import BasePage


class LoginPage(BasePage):
    EMAIL_INPUT = (By.ID, "login-email")
    PASSWORD_INPUT = (By.ID, "login-password")
    LOGIN_BTN = (By.ID, "login-btn")
    ERROR_MSG = (By.ID, "error-msg")
    SUCCESS_MSG = (By.ID, "success-msg")

    def open(self, base_url):
        self.driver.get(f"{base_url}/login")

    def login(self, email, password):
        self.type_text(self.EMAIL_INPUT, email)
        self.type_text(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BTN)

    def get_error_message(self):
        return self.get_text(self.ERROR_MSG)

    def get_success_message(self):
        return self.get_text(self.SUCCESS_MSG)
