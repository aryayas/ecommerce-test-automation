import pytest

from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.signup_page import SignupPage
from utils.data_loader import new_user

pytestmark = [pytest.mark.ui, pytest.mark.regression]


@pytest.mark.smoke
def test_register_new_user_and_delete_account(driver):
    user = new_user()

    LoginPage(driver).load().start_signup(user["name"], user["email"])
    signup = SignupPage(driver)
    assert signup.is_loaded(), "Account information form did not open"

    signup.fill_account_details(user)
    assert signup.create_account(), "'ACCOUNT CREATED!' message not shown"
    signup.continue_after_creation()

    home = HomePage(driver)
    assert home.logged_in_user() == user["name"]
    # Clean up so the practice site is not filled with test accounts
    assert home.delete_account(), "'ACCOUNT DELETED!' message not shown"


def test_signup_with_existing_email_shows_error(driver, api_user):
    login = LoginPage(driver).load()
    login.start_signup("Duplicate User", api_user["email"])
    assert login.signup_error() == "Email Address already exist!"
