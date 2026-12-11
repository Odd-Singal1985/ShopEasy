
import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)
        self.delay = 1.5  # Delay after each action

    def find(self, locator):
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        )

    def click(self, locator):
        elem = self.wait.until(
            EC.element_to_be_clickable(locator)
        )
        time.sleep(self.delay)
        elem.click()
        time.sleep(self.delay)

    def type_text(self, locator, text):
        elem = self.find(locator)
        elem.clear()
        time.sleep(self.delay)
        if text:
            elem.send_keys(text)
        time.sleep(self.delay)

    def get_text(self, locator):
        time.sleep(self.delay)
        return self.find(locator).text.strip()
