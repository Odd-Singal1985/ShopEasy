import csv
import os
from datetime import datetime
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from tests.utils.data_reader import load_config

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPORTS_DIR = os.path.join(ROOT_DIR, "reports")
SCREENSHOTS_DIR = os.path.join(REPORTS_DIR, "screenshots")
CSV_REPORT_PATH = os.path.join(REPORTS_DIR, "test_results.csv")

test_results = []


def record_result(test_id, description, input_data, expected, actual, status):
    test_results.append({
        "Test ID": test_id,
        "Description": description,
        "Input": input_data,
        "Expected": expected,
        "Actual": actual,
        "Status": status,
        "Timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    })


@pytest.fixture(scope="session")
def config():
    return load_config()


@pytest.fixture(scope="function")
def driver(config, request):
    # Step 1: Create a WebDriver session
    options = Options()
    if config.get("headless", False):
        options.add_argument("--headless=new")
    options.add_argument(f"--window-size={config.get('window_size', '1280,800')}")
    options.add_argument("--disable-notifications")
    options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
    })

    browser = webdriver.Chrome(options=options)
    yield browser

    # Capture screenshot if the test failed
    if hasattr(request.node, "rep_call") and request.node.rep_call.failed:
        os.makedirs(SCREENSHOTS_DIR, exist_ok=True)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        safe_name = request.node.name.replace("[", "_").replace("]", "").replace("/", "_")
        browser.save_screenshot(os.path.join(SCREENSHOTS_DIR, f"{safe_name}_{timestamp}.png"))

    # Step 7: End the session
    browser.quit()


@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)


def pytest_sessionfinish(session, exitstatus):
    os.makedirs(REPORTS_DIR, exist_ok=True)
    fieldnames = ["Test ID", "Description", "Input", "Expected", "Actual", "Status", "Timestamp"]
    with open(CSV_REPORT_PATH, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(test_results)

    passed = sum(1 for r in test_results if r["Status"] == "PASS")
    failed = sum(1 for r in test_results if r["Status"] == "FAIL")
    print(f"\n--- Test Summary: {passed} Passed, {failed} Failed (Total: {len(test_results)}) ---")
