# ShopEasy - Test Cases

| Test ID | Module | Description | Pre-conditions | Test Data (File + Row) | Steps | Expected Result | Actual Result | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| TC01 | Auth | Register with valid data | Flask app running | `register_data.csv` (Row 1) | 1. Open `/register` 2. Enter name, unique email, 10-digit mobile, password 3. Click Register | Redirected to `/login` with "Registration successful. Please log in." | Pending execution | Pending |
| TC02 | Auth | Register with an already-used email | `student@shopeasy.com` exists | `register_data.csv` (Row 2) | 1. Open `/register` 2. Enter existing email 3. Click Register | Error "Email is already registered." shown | Pending execution | Pending |
| TC03 | Auth | Register with invalid mobile number | Flask app running | `register_data.csv` (Row 3) | 1. Open `/register` 2. Enter 5-digit mobile `12345` 3. Click Register | Error "Enter a valid 10-digit mobile number." shown | Pending execution | Pending |
| TC04 | Auth | Login with valid credentials | `student@shopeasy.com` exists | `login_data.csv` (Row 1) | 1. Open `/login` 2. Enter valid email and password 3. Click Sign In | Redirected to `/products` showing "Smart Electronics" | Pending execution | Pending |
| TC05 | Auth | Login with wrong password | `student@shopeasy.com` exists | `login_data.csv` (Row 2) | 1. Open `/login` 2. Enter valid email and wrong password 3. Click Sign In | Error "Invalid email or password." shown | Pending execution | Pending |
| TC06 | Auth | Login with empty fields | Flask app running | `login_data.csv` (Row 3) | 1. Open `/login` 2. Leave fields empty 3. Click Sign In | Error "Email and password are required." shown | Pending execution | Pending |
| TC07 | Shop | Search for an existing product | Logged in | `shop_data.csv` (`search_existing`) | 1. Type "Wireless Earbuds" in search bar 2. Click Search | "Wireless Earbuds" product card is visible | Pending execution | Pending |
| TC08 | Shop | Search for a non-existent product | Logged in | `shop_data.csv` (`search_nonexistent`) | 1. Type "NonExistentGadgetXYZ" in search bar 2. Click Search | "No products found" message is displayed | Pending execution | Pending |
| TC09 | Cart | Add product to cart | Logged in | `shop_data.csv` (`product_name`) | 1. Click "Add to Cart" on Wireless Earbuds | Cart badge count increases by 1 | Pending execution | Pending |
| TC10 | Cart | Remove product from cart | Product in cart | `shop_data.csv` (`product_name`) | 1. Open `/cart` 2. Click Remove on Wireless Earbuds | Cart updates and shows empty cart message | Pending execution | Pending |
| TC11 | Checkout | Checkout with valid details | Product in cart | `shop_data.csv` (`full_name`, `address`, `mobile`) | 1. Open `/cart` 2. Click Checkout 3. Fill details 4. Click Place Order | Order confirmation page with "Order placed successfully!" | Pending execution | Pending |
| TC12 | Auth | Logout redirects to login page | Logged in | N/A | 1. Click Logout in navbar | Redirected to `/login` | Pending execution | Pending |
