
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from tests.pages.base_page import BasePage


class ProductsPage(BasePage):

    SEARCH_INPUT = (By.ID, "search-input")
    SEARCH_BTN = (By.ID, "search-btn")
    CART_COUNT = (By.ID, "cart-count")
    NAV_CART = (By.ID, "nav-cart")
    NAV_LOGOUT = (By.ID, "nav-logout")
    NO_PRODUCTS_MSG = (By.ID, "no-products-msg")
    PRODUCT_CARDS = (By.CSS_SELECTOR, ".product-card")

    def get_hero_heading(self):
        return self.get_text((By.CSS_SELECTOR, ".hero h1"))

    def search_product(self, term):
        search_box = WebDriverWait(self.driver, 15).until(
            EC.element_to_be_clickable(self.SEARCH_INPUT)
        )
        search_box.clear()
        search_box.send_keys(term)

        search_button = WebDriverWait(self.driver, 15).until(
            EC.element_to_be_clickable(self.SEARCH_BTN)
        )
        search_button.click()

        WebDriverWait(self.driver, 15).until(
            lambda driver: "q=" in driver.current_url
        )

        WebDriverWait(self.driver, 15).until(
            lambda driver:
                driver.find_elements(*self.NO_PRODUCTS_MSG)
                or driver.find_elements(*self.PRODUCT_CARDS)
        )

    def is_product_visible(self, product_name):
        locator = (
            By.CSS_SELECTOR,
            f'.product-card[data-product-name="{product_name}"]'
        )
        return WebDriverWait(self.driver, 15).until(
            EC.visibility_of_element_located(locator)
        ).is_displayed()

    def get_no_products_text(self):
        element = WebDriverWait(self.driver, 15).until(
            EC.visibility_of_element_located(self.NO_PRODUCTS_MSG)
        )
        return element.text.strip()

    def get_cart_count(self):
        count = self.driver.execute_script("""
            const badge = document.getElementById('cart-count');
            return badge ? badge.textContent.trim() : '0';
        """)
        return int(count or 0)

    def add_product_to_cart(self, product_name):
        old_count = self.get_cart_count()

        button_locator = (
            By.CSS_SELECTOR,
            f'.product-card[data-product-name="{product_name}"] .add-to-cart-btn'
        )

        button = WebDriverWait(self.driver, 15).until(
            EC.element_to_be_clickable(button_locator)
        )

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            button
        )

        function_exists = self.driver.execute_script(
            "return typeof window.addToCart === 'function';"
        )

        if not function_exists:
            raise AssertionError(
                "addToCart() JavaScript function is not loaded."
            )

        self.driver.execute_script("arguments[0].click();", button)

        try:
            WebDriverWait(self.driver, 15).until(
                lambda driver: self.get_cart_count() > old_count
            )
        except Exception:
            browser_state = self.driver.execute_script("""
                return {
                    cartCount: document.getElementById('cart-count')?.textContent,
                    functionType: typeof window.addToCart
                };
            """)
            raise AssertionError(
                f"Cart count did not increase. Previous count: {old_count}. "
                f"Browser state: {browser_state}"
            )

    def go_to_cart(self):
        cart_link = WebDriverWait(self.driver, 15).until(
            EC.presence_of_element_located(self.NAV_CART)
        )

        cart_url = cart_link.get_attribute("href")

        self.driver.execute_script(
            "arguments[0].click();",
            cart_link
        )

        try:
            WebDriverWait(self.driver, 15).until(
                EC.url_contains("/cart")
            )
        except Exception:
            raise AssertionError(
                f"Could not navigate to cart. "
                f"Current URL: {self.driver.current_url}. "
                f"Cart link URL: {cart_url}"
            )

    def logout(self):
        logout_link = WebDriverWait(self.driver, 15).until(
            EC.element_to_be_clickable(self.NAV_LOGOUT)
        )
        logout_link.click()

        WebDriverWait(self.driver, 15).until(
            EC.url_contains("/login")
        )
