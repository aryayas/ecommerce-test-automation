"""Central configuration. Values come from environment variables (.env file locally,
GitHub Secrets in CI) so no URL or password is hard-coded inside tests."""

import os

from dotenv import load_dotenv

load_dotenv()


class Config:
    BASE_URL = os.getenv("BASE_URL", "https://automationexercise.com")
    API_BASE_URL = os.getenv("API_BASE_URL", "https://automationexercise.com/api")

    # A pre-registered account used by login tests. Create it once on the site
    # and put the values in your local .env file.
    TEST_EMAIL = os.getenv("TEST_EMAIL", "")
    TEST_PASSWORD = os.getenv("TEST_PASSWORD", "")
    TEST_NAME = os.getenv("TEST_NAME", "Yash Arya")

    BROWSER = os.getenv("BROWSER", "chrome").lower()
    EXPLICIT_WAIT = int(os.getenv("EXPLICIT_WAIT", "10"))
    PAGE_LOAD_TIMEOUT = int(os.getenv("PAGE_LOAD_TIMEOUT", "30"))
    API_TIMEOUT = int(os.getenv("API_TIMEOUT", "15"))
