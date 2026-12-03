import pytest

from pages.products_page import ProductsPage
from utils.data_loader import load_json

pytestmark = [pytest.mark.ui, pytest.mark.regression]

SEARCH_TERMS = load_json("users.json")["search_terms"]


def test_all_products_page_lists_products(driver):
    products = ProductsPage(driver).load()
    assert products.heading() == "ALL PRODUCTS"
    assert len(products.result_names()) > 0


@pytest.mark.smoke
@pytest.mark.parametrize("term", SEARCH_TERMS)
def test_search_returns_matching_products(driver, term):
    products = ProductsPage(driver).load()
    products.search(term)

    assert products.heading() == "SEARCHED PRODUCTS"
    names = products.result_names()
    assert names, f"No results for '{term}'"


def test_product_detail_shows_all_fields(driver):
    products = ProductsPage(driver).load()
    products.open_product(0)
    details = products.product_details()

    assert details["name"], "Product name missing"
    assert details["price"].startswith("Rs."), f"Unexpected price format: {details['price']}"
    for field in ("category", "availability", "condition", "brand"):
        assert details.get(field), f"'{field}' missing on product detail page"


def test_women_dress_category_heading(driver):
    products = ProductsPage(driver).load()
    products.open_women_dress_category()
    assert products.heading() == "WOMEN - DRESS PRODUCTS"
