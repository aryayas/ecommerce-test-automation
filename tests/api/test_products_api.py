"""API 1-6 from https://automationexercise.com/api_list"""

import pytest

pytestmark = [pytest.mark.api, pytest.mark.regression]

PRODUCT_FIELDS = {"id", "name", "price", "brand", "category"}


@pytest.mark.smoke
def test_get_all_products(api_client):
    resp = api_client.get("productsList")
    assert resp.http_status == 200
    assert resp.response_code == 200
    products = resp.body["products"]
    assert len(products) > 0
    for product in products:
        missing = PRODUCT_FIELDS - product.keys()
        assert not missing, f"Product {product.get('id')} missing fields: {missing}"


def test_post_to_products_list_not_supported(api_client):
    resp = api_client.post("productsList")
    assert resp.response_code == 405
    assert resp.message == "This request method is not supported."


@pytest.mark.smoke
def test_get_all_brands(api_client):
    resp = api_client.get("brandsList")
    assert resp.response_code == 200
    brands = resp.body["brands"]
    assert len(brands) > 0
    assert all("brand" in b for b in brands)


def test_put_to_brands_list_not_supported(api_client):
    resp = api_client.put("brandsList")
    assert resp.response_code == 405
    assert resp.message == "This request method is not supported."


@pytest.mark.parametrize("term", ["top", "tshirt", "jean"])
def test_search_product(api_client, term):
    resp = api_client.post("searchProduct", data={"search_product": term})
    assert resp.response_code == 200
    assert len(resp.body["products"]) > 0, f"No products returned for '{term}'"


def test_search_product_without_parameter(api_client):
    resp = api_client.post("searchProduct")
    assert resp.response_code == 400
    assert resp.message == "Bad request, search_product parameter is missing in POST request."


def test_products_api_responds_within_3_seconds(api_client):
    resp = api_client.get("productsList")
    assert resp.elapsed_ms < 3000, f"Slow response: {resp.elapsed_ms} ms"


@pytest.mark.xfail(reason="BUG-003: JSON body is served with Content-Type text/html", strict=False)
def test_products_api_returns_json_content_type(api_client):
    resp = api_client.get("productsList")
    assert "application/json" in resp.raw.headers.get("Content-Type", "")


@pytest.mark.xfail(reason="BUG-001: API returns HTTP 200 while body says responseCode 405", strict=False)
def test_http_status_matches_response_code_for_unsupported_method(api_client):
    """Known bug, logged in docs/bug_reports.md and GitHub Issues.
    A client that only checks the HTTP status would think this call succeeded."""
    resp = api_client.post("productsList")
    assert resp.http_status == resp.response_code == 405
