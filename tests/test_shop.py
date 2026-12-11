
from tests.conftest import record_result
from tests.pages.cart_page import CartPage
from tests.pages.checkout_page import CheckoutPage
from tests.pages.login_page import LoginPage
from tests.pages.products_page import ProductsPage
from tests.utils.data_reader import load_csv

shop_data = load_csv("shop_data.csv")[0]


def login_valid_user(driver, config):
    login_page = LoginPage(driver)
    login_page.open(config["base_url"])
    login_page.login(
        config["valid_user"]["email"],
        config["valid_user"]["password"]
    )
    return ProductsPage(driver)


def test_tc07_search_existing_product(driver, config):
    products_page = login_valid_user(driver, config)
    term = shop_data["search_existing"]

    products_page.search_product(term)

    actual = "Not visible"
    status = "FAIL"

    try:
        visible = products_page.is_product_visible(term)
        actual = f"{term} visible={visible}"
        assert visible
        status = "PASS"
    finally:
        record_result(
            "TC07",
            "Search for an existing product",
            term,
            f"{term} visible",
            actual,
            status
        )


def test_tc08_search_nonexistent_product(driver, config):
    products_page = login_valid_user(driver, config)
    term = shop_data["search_nonexistent"]

    products_page.search_product(term)

    actual = ""
    status = "FAIL"

    try:
        actual = products_page.get_no_products_text()
        assert shop_data["no_products_msg"] in actual
        status = "PASS"
    finally:
        record_result(
            "TC08",
            "Search for a non-existent product",
            term,
            shop_data["no_products_msg"],
            actual,
            status
        )


def test_tc09_add_product_to_cart(driver, config):
    products_page = login_valid_user(driver, config)
    product_name = shop_data["product_name"]

    before_count = products_page.get_cart_count()
    products_page.add_product_to_cart(product_name)

    actual = ""
    status = "FAIL"

    try:
        after_count = products_page.get_cart_count()
        actual = f"count {before_count} -> {after_count}"
        assert after_count == before_count + 1
        status = "PASS"
    finally:
        record_result(
            "TC09",
            "Add product to cart",
            product_name,
            "Cart count increases by 1",
            actual,
            status
        )


def test_tc10_remove_product_from_cart(driver, config):
    products_page = login_valid_user(driver, config)
    product_name = shop_data["product_name"]

    products_page.add_product_to_cart(product_name)
    products_page.go_to_cart()

    cart_page = CartPage(driver)

    cart_page.remove_product(product_name)

    actual = ""
    status = "FAIL"

    try:
        product_present = cart_page.is_product_in_cart(product_name)

        actual = f"product_present={product_present}"

        assert product_present is False

        status = "PASS"

    finally:
        record_result(
            "TC10",
            "Remove product from cart",
            product_name,
            "Selected product removed from cart",
            actual,
            status
        )


def test_tc11_checkout_valid_details(driver, config):
    products_page = login_valid_user(driver, config)
    product_name = shop_data["product_name"]

    products_page.add_product_to_cart(product_name)
    products_page.go_to_cart()

    cart_page = CartPage(driver)
    cart_page.proceed_to_checkout()

    checkout_page = CheckoutPage(driver)

    checkout_page.place_order(
        shop_data["full_name"],
        shop_data["address"],
        shop_data["mobile"]
    )

    actual = ""
    status = "FAIL"

    try:
        actual = checkout_page.get_success_message()
        assert shop_data["order_success_msg"] in actual
        status = "PASS"
    finally:
        record_result(
            "TC11",
            "Checkout with valid details",
            shop_data["full_name"],
            shop_data["order_success_msg"],
            actual,
            status
        )


def test_tc12_logout(driver, config):
    products_page = login_valid_user(driver, config)

    products_page.logout()

    actual = ""
    status = "FAIL"

    try:
        actual = driver.current_url
        assert "/login" in actual
        status = "PASS"
    finally:
        record_result(
            "TC12",
            "Logout redirects to login page",
            "Click Logout",
            "/login",
            actual,
            status
        )
