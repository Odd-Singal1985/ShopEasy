# ShopEasy - Project Report

## 1. Abstract
ShopEasy is a mini e-commerce web application for electronics built using Python, Flask, SQLite, HTML, CSS, and JavaScript. It is paired with an automated end-to-end test suite written in Python using Selenium 4, pytest, and pytest-html. The project demonstrates full-stack web development alongside data-driven browser automation using the Page Object Model.

## 2. Introduction
Manual testing of web applications is repetitive and error-prone when features change. Automated browser testing solves this by running repeatable checks against the live user interface. ShopEasy provides a clean online store workflow—registration, login, product browsing, search, cart management, and checkout—and verifies each workflow automatically with Selenium.

## 3. Objectives
- Build a working electronics e-commerce web application with Flask and SQLite.
- Implement server-side input validation and hashed password storage.
- Design a clean, responsive user interface with stable element IDs for automation.
- Automate 12 functional test cases using Selenium 4, Page Object Model, and external CSV/JSON test data.
- Generate HTML and CSV test execution reports.

## 4. System Architecture

```text
+-------------------------------------------------------+
|              Selenium 4 + pytest (Tests)              |
|  Page Objects (POM)  <--  External Data (CSV / JSON)  |
+---------------------------+---------------------------+
                            | Chrome WebDriver
                            v
+-------------------------------------------------------+
|              Frontend (Jinja2 + CSS + JS)             |
|   Login / Register / Products / Cart / Checkout       |
+---------------------------+---------------------------+
                            | HTTP Requests
                            v
+-------------------------------------------------------+
|                Backend (Python + Flask)               |
|   Routes, Session Auth, Validation, Cart & Orders     |
+---------------------------+---------------------------+
                            | SQL Queries
                            v
+-------------------------------------------------------+
|               Database (SQLite - shopeasy.db)         |
|   users, products, cart, orders, order_items          |
+-------------------------------------------------------+
```

## 5. Modules
1. **Authentication Module:** Handles user registration (`/register`), login (`/login`), session management, and logout (`/logout`).
2. **Product Catalog Module:** Displays 8 seeded electronics products with category filtering (`All`, `Audio`, `Wearables`, `Accessories`) and keyword search (`/products`).
3. **Cart Module:** Supports adding items (`/cart/add`), updating quantities (`/cart/update`), removing items (`/cart/remove`), and calculating subtotal, delivery charge, and total (`/cart`).
4. **Checkout Module:** Collects delivery details, creates records in `orders` and `order_items`, clears the cart, and displays the order confirmation (`/order-success`).
5. **Automation Testing Module:** Implements 12 test cases across `test_auth.py` and `test_shop.py` using Page Object classes and `conftest.py` fixtures.

## 6. Testing Methodology
Each Selenium test follows the 7-step structure:
1. Create a WebDriver session (handled by `driver` fixture in `conftest.py` using Selenium Manager).
2. Navigate to a web page.
3. Locate web elements using stable `id` and `data-product-name` attributes.
4. Perform actions (typing, clicking) with explicit `WebDriverWait`.
5. Assert the expected outcome.
6. Report the results to `reports/test_report.html` and `reports/test_results.csv`.
7. End the session (`driver.quit()`).

All test inputs are read from `tests/test_data/` (`config.json`, `login_data.csv`, `register_data.csv`, `shop_data.csv`), and UI locators are encapsulated in `tests/pages/`.

## 7. Test Results Summary
- Total Test Cases: 12 (TC01–TC12)
- Output Reports: `reports/test_report.html` (pytest-html) and `reports/test_results.csv`
- Failure Screenshots: Automatically saved to `reports/screenshots/` on test failure.

## 8. Conclusion
ShopEasy demonstrates how a Flask and SQLite web application can be tested end-to-end using Selenium 4 and pytest. Separating test data into CSV/JSON files and using the Page Object Model keeps the test suite easy to maintain and extend.
