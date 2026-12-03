"""API 7-14 from https://automationexercise.com/api_list"""

import pytest

from utils.data_loader import new_user

pytestmark = [pytest.mark.api, pytest.mark.regression]


@pytest.mark.smoke
def test_account_lifecycle(api_client):
    """create -> get details -> update -> verify login -> delete -> login fails"""
    user = new_user()

    created = api_client.create_account(user)
    assert created.response_code == 201
    assert created.message == "User created!"

    try:
        details = api_client.get("getUserDetailByEmail", params={"email": user["email"]})
        assert details.response_code == 200
        assert details.body["user"]["email"] == user["email"]
        assert details.body["user"]["name"] == user["name"]

        user["city"] = "Jodhpur"
        updated = api_client.put("updateAccount", data={**user})
        assert updated.response_code == 200
        assert updated.message == "User updated!"

        details = api_client.get("getUserDetailByEmail", params={"email": user["email"]})
        assert details.body["user"]["city"] == "Jodhpur"

        login = api_client.verify_login(user["email"], user["password"])
        assert login.response_code == 200
        assert login.message == "User exists!"
    finally:
        deleted = api_client.delete_account(user["email"], user["password"])

    assert deleted.response_code == 200
    assert deleted.message == "Account deleted!"

    after = api_client.verify_login(user["email"], user["password"])
    assert after.response_code == 404


def test_create_account_with_existing_email(api_client, api_user):
    resp = api_client.create_account(api_user)
    assert resp.response_code == 400
    assert resp.message == "Email already exists!"


def test_verify_login_without_email(api_client):
    resp = api_client.post("verifyLogin", data={"password": "anything"})
    assert resp.response_code == 400
    assert resp.message == "Bad request, email or password parameter is missing in POST request."


def test_verify_login_with_delete_method(api_client):
    resp = api_client.delete("verifyLogin")
    assert resp.response_code == 405
    assert resp.message == "This request method is not supported."


def test_verify_login_with_invalid_details(api_client):
    resp = api_client.verify_login("not.a.real.user@example.com", "WrongPass123")
    assert resp.response_code == 404
    assert resp.message == "User not found!"
