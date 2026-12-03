# Bug Reports

Bugs found while testing [automationexercise.com](https://automationexercise.com).
Each one is also raised as a GitHub Issue using the bug report template, with
`severity:` and `priority:` labels. The related automated test is kept in the suite
and marked `xfail`, so the HTML report shows it as a known failure instead of hiding it.

**Severity** = how badly the defect affects the product (technical impact).
**Priority** = how soon it should be fixed (business urgency).

| ID | Title | Severity | Priority | Status |
|----|-------|----------|----------|--------|
| BUG-001 | API returns HTTP 200 for errors; real code only in body | Major | P2 | Open |
| BUG-002 | Full-page ads cover buttons and block the checkout flow | Major | P1 | Open |
| BUG-003 | API serves JSON with Content-Type text/html | Minor | P3 | Open |

---

## BUG-001: API returns HTTP 200 for errors; the real code is only in the body

- **Environment:** REST API, Postman and Python requests, Windows 11
- **Endpoint:** `POST https://automationexercise.com/api/productsList`
- **Steps to reproduce:**
  1. Send a POST request to `/api/productsList` with no body.
  2. Check the HTTP status code and the JSON body.
- **Expected result:** HTTP status `405 Method Not Allowed`.
- **Actual result:** HTTP status `200 OK`. The body says `{"responseCode": 405, "message": "This request method is not supported."}`.
- **Impact:** Any client, monitoring tool or test that checks only the HTTP status will treat a failed call as a success. The same pattern appears on other endpoints (400 and 404 cases).
- **Severity:** Major | **Priority:** P2
- **Automated test:** `tests/api/test_products_api.py::test_http_status_matches_response_code_for_unsupported_method` (xfail)

## BUG-002: Full-page ads cover buttons and block the checkout flow

- **Environment:** Chrome (latest), Windows 11, UI
- **Steps to reproduce:**
  1. Open the home page and click "Products".
  2. Click "View Product" or "Add to cart" on any product.
- **Expected result:** The product page opens or the item is added to the cart.
- **Actual result:** Often a full-screen Google vignette ad opens (`#google_vignette` in the URL) or an ad iframe sits on top of the button, so the click does not reach it.
- **Impact:** Users can be blocked from adding items or checking out, which directly affects sales. It also makes automated tests flaky.
- **Workaround in framework:** ad hosts blocked in Chrome options (`conftest.py`), and `BasePage.dismiss_ads()` removes ad iframes and reloads past the vignette.
- **Severity:** Major | **Priority:** P1

## BUG-003: API serves JSON with Content-Type text/html

- **Environment:** REST API, Postman
- **Endpoint:** `GET https://automationexercise.com/api/productsList`
- **Steps to reproduce:**
  1. Send the request and open the response headers.
- **Expected result:** `Content-Type: application/json`
- **Actual result:** `Content-Type: text/html; charset=utf-8`, even though the body is JSON.
- **Impact:** Client libraries do not parse the body as JSON automatically (`response.json()` style helpers can fail); the framework has to parse the text itself.
- **Severity:** Minor | **Priority:** P3
- **Automated test:** `tests/api/test_products_api.py::test_products_api_returns_json_content_type` (xfail)
