"""Helpers for test data: fixed data from JSON and random data from Faker."""

import json
from pathlib import Path

from faker import Faker

DATA_DIR = Path(__file__).resolve().parent.parent / "test_data"
fake = Faker("en_IN")


def load_json(file_name: str) -> dict:
    with open(DATA_DIR / file_name, encoding="utf-8") as f:
        return json.load(f)


def new_user() -> dict:
    """A fresh, unique user for signup / createAccount tests."""
    first = fake.first_name()
    last = fake.last_name()
    return {
        "name": f"{first} {last}",
        "email": f"qa.{fake.unique.user_name()}.{fake.random_int(1000, 9999)}@example.com",
        "password": fake.password(length=10),
        "title": "Mr",
        "birth_date": "15",
        "birth_month": "6",
        "birth_month_name": "June",
        "birth_year": "1999",
        "firstname": first,
        "lastname": last,
        "company": "QA Test Co",
        "address1": fake.street_address(),
        "address2": "Near Test Lane",
        "country": "India",
        "state": "Rajasthan",
        "city": "Jaipur",
        "zipcode": "302001",
        "mobile_number": "9" + str(fake.random_number(digits=9, fix_len=True)),
    }
