import pytest

from pages.cart_page import CartPage
from pages.products_page import ProductsPage

pytestmark = [pytest.mark.ui, pytest.mark.regression]

# Product ids on automationexercise.com: 1 = Blue Top, 2 = Men Tshirt
BLUE_TOP, MEN_TSHIRT = 1, 2


@pytest.mark.smoke
def test_add_two_products_to_cart(driver):
    products = ProductsPage(driver).load()
    products.add_to_cart(BLUE_TOP)
    products.add_to_cart(MEN_TSHIRT, view_cart=True)

    names = CartPage(driver).item_names()
    assert "Blue Top" in names
    assert "Men Tshirt" in names


def test_same_product_twice_increases_quantity(driver):
    products = ProductsPage(driver).load()
    products.add_to_cart(BLUE_TOP)
    products.add_to_cart(BLUE_TOP, view_cart=True)

    assert CartPage(driver).quantity_of(BLUE_TOP) == 2


def test_remove_product_from_cart(driver):
    ProductsPage(driver).load().add_to_cart(BLUE_TOP, view_cart=True)
    cart = CartPage(driver)
    cart.remove_item(BLUE_TOP)
    assert "Blue Top" not in cart.item_names()
