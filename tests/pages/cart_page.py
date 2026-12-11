
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from tests.pages.base_page import BasePage


class CartPage(BasePage):

    CHECKOUT_BTN = (By.ID, "checkout-btn")
    EMPTY_CART_MSG = (By.ID, "empty-cart-msg")

    def open(self, base_url):
        self.driver.get(f"{base_url}/cart")

    def remove_product(self, product_name):
        wait = WebDriverWait(self.driver, 20)

        product_locator = (
            By.CSS_SELECTOR,
            f'.cart-item[data-product-name="{product_name}"]'
        )

        product = wait.until(
            EC.visibility_of_element_located(product_locator)
        )

        remove_button = product.find_element(
            By.CSS_SELECTOR,
            ".remove-btn"
        )

        remove_form = remove_button.find_element(
            By.XPATH,
            "./ancestor::form"
        )

        self.driver.execute_script(
            "arguments[0].requestSubmit();",
            remove_form
        )

        try:
            wait.until(EC.staleness_of(product))
        except Exception:
            wait.until(
                lambda driver:
                    len(driver.find_elements(*product_locator)) == 0
            )

        if self.is_product_in_cart(product_name):
            raise AssertionError(
                f"Product '{product_name}' is still in the cart."
            )

    def is_product_in_cart(self, product_name):
        product_locator = (
            By.CSS_SELECTOR,
            f'.cart-item[data-product-name="{product_name}"]'
        )

        return len(
            self.driver.find_elements(*product_locator)
        ) > 0

    def is_cart_empty(self):
        message = WebDriverWait(self.driver, 15).until(
            EC.visibility_of_element_located(self.EMPTY_CART_MSG)
        )

        return message.is_displayed()

    def proceed_to_checkout(self):
        wait = WebDriverWait(self.driver, 15)

        checkout_button = wait.until(
            EC.presence_of_element_located(self.CHECKOUT_BTN)
        )

        checkout_url = checkout_button.get_attribute("href")

        if not checkout_url:
            raise AssertionError(
                "Checkout button does not have a valid URL."
            )

        self.driver.get(checkout_url)

        wait.until(
            lambda driver:
                "/checkout" in driver.current_url
                or "/login" in driver.current_url
                or "/cart" in driver.current_url
        )

        if "/checkout" not in self.driver.current_url:
            raise AssertionError(
                f"Checkout did not open. Current URL: "
                f"{self.driver.current_url}. "
                f"The cart may be empty or the user may have been redirected."
            )
