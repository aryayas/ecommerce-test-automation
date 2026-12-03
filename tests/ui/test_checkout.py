import pytest

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from utils.data_loader import load_json

pytestmark = [pytest.mark.ui, pytest.mark.regression]

CARD = load_json("users.json")["payment_card"]


@pytest.mark.smoke
def test_end_to_end_order(driver, api_user):
    """Login -> add 2 products -> cart -> checkout -> pay -> order placed."""
    LoginPage(driver).load().login(api_user["email"], api_user["password"])

    products = ProductsPage(driver).load()
    products.add_to_cart(1)
    products.add_to_cart(2, view_cart=True)

    CartPage(driver).proceed_to_checkout()
    checkout = CheckoutPage(driver)
    assert api_user["city"] in checkout.delivery_address_text()
    assert len(checkout.review_item_names()) == 2

    checkout.place_order()
    assert checkout.pay(CARD), "'ORDER PLACED!' message not shown"


def test_checkout_asks_guest_to_login(driver):
    ProductsPage(driver).load().add_to_cart(1, view_cart=True)
    cart = CartPage(driver)
    cart.proceed_to_checkout()
    assert cart.is_visible(cart.CHECKOUT_LOGIN_LINK), "Guest was not asked to register/login"
