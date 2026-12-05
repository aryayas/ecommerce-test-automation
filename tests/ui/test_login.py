import pytest

from pages.home_page import HomePage
from pages.login_page import LoginPage
from utils.data_loader import load_json

pytestmark = [pytest.mark.ui, pytest.mark.regression]

INVALID = load_json("users.json")["invalid_login"]


@pytest.mark.smoke
def test_valid_login(driver, registered_user):
    login = LoginPage(driver).load()
    login.login(registered_user["email"], registered_user["password"])

    logged_in_as = HomePage(driver).logged_in_user()
    if not logged_in_as and login.is_visible(login.LOGIN_ERROR, timeout=2):
        pytest.fail(
            f"Site rejected the login: '{login.login_error()}'. "
            "Check TEST_EMAIL and TEST_PASSWORD in .env"
        )
    assert logged_in_as == registered_user["name"]


def test_invalid_login_shows_error(driver):
    login = LoginPage(driver).load()
    login.login(INVALID["email"], INVALID["password"])
    assert login.login_error() == "Your email or password is incorrect!"


def test_logout_returns_to_login_page(driver, registered_user):
    LoginPage(driver).load().login(registered_user["email"], registered_user["password"])
    home = HomePage(driver)
    home.logout()
    assert "/login" in home.current_url


def test_login_with_account_created_via_api(driver, api_user):
    """Hybrid test: account is created through the API (fast setup),
    then the login is checked through the browser."""
    LoginPage(driver).load().login(api_user["email"], api_user["password"])
    assert HomePage(driver).logged_in_user() == api_user["name"]