import pytest

from pages.home_page import HomePage

pytestmark = [pytest.mark.ui, pytest.mark.regression]


@pytest.mark.smoke
def test_home_page_loads(driver):
    home = HomePage(driver).load()
    assert home.is_loaded(), "Logo not visible - home page did not load"
    assert "Automation Exercise" in home.title


def test_navigation_to_products(driver):
    home = HomePage(driver).load()
    home.go_to_products()
    assert "/products" in home.current_url


def test_navigation_to_cart(driver):
    home = HomePage(driver).load()
    home.go_to_cart()
    assert "/view_cart" in home.current_url
