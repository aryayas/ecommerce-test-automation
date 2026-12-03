# Test Scenarios

Application under test: [automationexercise.com](https://automationexercise.com)
Prepared by: Yash Arya

The first draft of these scenarios was written with help from an AI assistant, then
reviewed and corrected by hand after exploring the site manually. Every scenario below
is mapped to an automated test.

## UI scenarios

| ID | Scenario | Expected result | Suite | Automated test |
|----|----------|-----------------|-------|----------------|
| UI-01 | Open home page | Logo visible, title contains "Automation Exercise" | Smoke | `test_home.py::test_home_page_loads` |
| UI-02 | Navigate to Products | URL contains /products | Regression | `test_home.py::test_navigation_to_products` |
| UI-03 | Navigate to Cart | URL contains /view_cart | Regression | `test_home.py::test_navigation_to_cart` |
| UI-04 | Login with valid credentials | "Logged in as <name>" shown | Smoke | `test_login.py::test_valid_login` |
| UI-05 | Login with wrong password | "Your email or password is incorrect!" | Regression | `test_login.py::test_invalid_login_shows_error` |
| UI-06 | Logout | Redirected to login page | Regression | `test_login.py::test_logout_returns_to_login_page` |
| UI-07 | Login with account created via API | Logged in with the API user's name | Regression | `test_login.py::test_login_with_account_created_via_api` |
| UI-08 | Register a new user, then delete account | "ACCOUNT CREATED!" then "ACCOUNT DELETED!" | Smoke | `test_signup.py::test_register_new_user_and_delete_account` |
| UI-09 | Signup with an existing email | "Email Address already exist!" | Regression | `test_signup.py::test_signup_with_existing_email_shows_error` |
| UI-10 | All Products page | Heading "ALL PRODUCTS", list not empty | Regression | `test_products.py::test_all_products_page_lists_products` |
| UI-11 | Search "top", "jeans", "dress" | Heading "SEARCHED PRODUCTS", results shown | Smoke | `test_products.py::test_search_returns_matching_products` |
| UI-12 | Product detail page | Name, price, category, availability, condition, brand shown | Regression | `test_products.py::test_product_detail_shows_all_fields` |
| UI-13 | Women > Dress category | Heading "WOMEN - DRESS PRODUCTS" | Regression | `test_products.py::test_women_dress_category_heading` |
| UI-14 | Add 2 different products to cart | Both appear in cart | Smoke | `test_cart.py::test_add_two_products_to_cart` |
| UI-15 | Add same product twice | Quantity is 2 | Regression | `test_cart.py::test_same_product_twice_increases_quantity` |
| UI-16 | Remove product from cart | Product no longer in cart | Regression | `test_cart.py::test_remove_product_from_cart` |
| UI-17 | Full order: login, cart, checkout, pay | "ORDER PLACED!" | Smoke | `test_checkout.py::test_end_to_end_order` |
| UI-18 | Guest clicks Proceed To Checkout | Asked to Register / Login | Regression | `test_checkout.py::test_checkout_asks_guest_to_login` |

## API scenarios

| ID | Endpoint | Method | Expected responseCode | Suite | Automated test |
|----|----------|--------|-----------------------|-------|----------------|
| API-01 | /productsList | GET | 200, products have id/name/price/brand/category | Smoke | `test_get_all_products` |
| API-02 | /productsList | POST | 405 | Regression | `test_post_to_products_list_not_supported` |
| API-03 | /brandsList | GET | 200 | Smoke | `test_get_all_brands` |
| API-04 | /brandsList | PUT | 405 | Regression | `test_put_to_brands_list_not_supported` |
| API-05 | /searchProduct | POST | 200 | Regression | `test_search_product` |
| API-06 | /searchProduct (no param) | POST | 400 | Regression | `test_search_product_without_parameter` |
| API-07 | Account lifecycle: create, get, update, verify, delete | POST/GET/PUT/DELETE | 201, 200, 200, 200, 200, then 404 | Smoke | `test_account_lifecycle` |
| API-08 | /createAccount (existing email) | POST | 400 | Regression | `test_create_account_with_existing_email` |
| API-09 | /verifyLogin (no email) | POST | 400 | Regression | `test_verify_login_without_email` |
| API-10 | /verifyLogin | DELETE | 405 | Regression | `test_verify_login_with_delete_method` |
| API-11 | /verifyLogin (wrong details) | POST | 404 | Regression | `test_verify_login_with_invalid_details` |
| API-12 | /productsList response time | GET | Under 3 seconds | Regression | `test_products_api_responds_within_3_seconds` |
