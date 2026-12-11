import time
import pytest
from tests.conftest import record_result
from tests.pages.login_page import LoginPage
from tests.pages.products_page import ProductsPage
from tests.pages.register_page import RegisterPage
from tests.utils.data_reader import load_csv

register_rows = load_csv("register_data.csv")
login_rows = load_csv("login_data.csv")


@pytest.mark.parametrize("row", register_rows, ids=[r["test_id"] for r in register_rows])
def test_register(driver, config, row):
    # Step 1: WebDriver session created by fixture
    register_page = RegisterPage(driver)
    login_page = LoginPage(driver)

    email = row["email"]
    if row["unique_email"].lower() == "true" and "@" in email:
        local, domain = email.split("@", 1)
        email = f"{local}+{int(time.time() * 1000)}@{domain}"

    # Step 2: Navigate to register page
    register_page.open(config["base_url"])

    # Step 3 & 4: Locate elements and perform registration
    register_page.register(row["name"], email, row["mobile"], row["password"])

    # Step 5: Assert the action did the correct thing
    actual = ""
    status = "FAIL"
    try:
        if row["expected_result"] == "success":
            actual = login_page.get_success_message()
            assert row["expected_text"] in actual
        elif "mobile" in row["description"].lower():
            actual = register_page.get_mobile_error()
            assert row["expected_text"] in actual
        else:
            actual = register_page.get_email_error()
            assert row["expected_text"] in actual
        status = "PASS"
    finally:
        # Step 6: Report the results
        record_result(row["test_id"], row["description"], email, row["expected_text"], actual, status)
    # Step 7: Session ended by fixture


@pytest.mark.parametrize("row", login_rows, ids=[r["test_id"] for r in login_rows])
def test_login(driver, config, row):
    # Step 1: WebDriver session created by fixture
    login_page = LoginPage(driver)
    products_page = ProductsPage(driver)

    # Step 2: Navigate to login page
    login_page.open(config["base_url"])

    # Step 3 & 4: Locate elements and perform login
    login_page.login(row["email"], row["password"])

    # Step 5: Assert the action did the correct thing
    actual = ""
    status = "FAIL"
    try:
        if row["expected_result"] == "success":
            actual = products_page.get_hero_heading()
            assert row["expected_text"] in actual
        else:
            actual = login_page.get_error_message()
            assert row["expected_text"] in actual
        status = "PASS"
    finally:
        # Step 6: Report the results
        record_result(row["test_id"], row["description"], row["email"], row["expected_text"], actual, status)
    # Step 7: Session ended by fixture
