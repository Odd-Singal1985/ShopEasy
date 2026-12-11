# ShopEasy - E-commerce Website with Selenium Automation Testing

ShopEasy is a simple electronics e-commerce web application built with Python, Flask, SQLite, HTML, CSS, and vanilla JavaScript, paired with an automated Selenium 4 + pytest test suite.

## Features

- User registration with server-side validation and hashed passwords (`werkzeug.security`)
- Session-based login and logout
- Electronics product catalog (8 seeded products across Audio, Wearables, and Accessories)
- Category filter chips and product search bar
- Shopping cart with quantity +/- controls, item removal, subtotal, delivery charge, and total
- Checkout form and order confirmation page with order ID
- Data-driven Selenium 4 test suite using Page Object Model (POM)
- Automated HTML report (`reports/test_report.html`), CSV summary (`reports/test_results.csv`), and failure screenshots (`reports/screenshots/`)

## Tech Stack

- **Backend:** Python 3, Flask
- **Database:** SQLite (`shopeasy.db`, auto-created and seeded on first run)
- **Frontend:** Jinja2 templates, HTML5, CSS3, vanilla JavaScript
- **Testing:** Selenium 4 (Selenium Manager), pytest, pytest-html

## Folder Structure

```text
shopeasy/
  app.py
  database.py
  requirements.txt
  pytest.ini
  README.md
  templates/
    base.html
    login.html
    register.html
    products.html
    cart.html
    checkout.html
    order_success.html
  static/
    css/style.css
    js/script.js
    images/
  tests/
    conftest.py
    test_auth.py
    test_shop.py
    pages/
      base_page.py
      login_page.py
      register_page.py
      products_page.py
      cart_page.py
      checkout_page.py
    test_data/
      config.json
      login_data.csv
      register_data.csv
      shop_data.csv
    utils/
      data_reader.py
  reports/
  docs/
    TEST_CASES.md
    PROJECT_REPORT.md
```

## Setup and Running

1. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
2. Start the Flask application:
   ```powershell
   python app.py
   ```
   The app runs at `http://127.0.0.1:5000`.
3. Open a second terminal in the `shopeasy` folder and run the Selenium tests:
   ```powershell
   pytest
   ```
4. View the generated reports:
   - HTML report: `reports/test_report.html`
   - CSV summary: `reports/test_results.csv`

## How Data-Driven Testing Works

All test inputs and expected messages are stored outside the test code in `tests/test_data/`:
- `config.json`: base URL, headless mode, window size, and valid user credentials.
- `login_data.csv`: valid and invalid login rows used with `@pytest.mark.parametrize`.
- `register_data.csv`: valid and invalid registration rows. The valid test appends a timestamp to the email so it stays unique on every run.
- `shop_data.csv`: search terms, product name, checkout details, and expected confirmation message.

## Viewing the Database

1. Download and open **DB Browser for SQLite**.
2. Click **Open Database** and select `shopeasy.db` in the project folder.
3. Use the **Browse Data** tab to inspect `users`, `products`, `cart`, `orders`, and `order_items`.
