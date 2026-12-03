"""Shared fixtures and hooks.

- driver:        a fresh Chrome/Firefox per UI test, always closed afterwards
- api_client:    one requests session for the whole run (no browser needed)
- api_user:      a throwaway account created via API and deleted after the test
- Screenshot of the browser is attached to the HTML report when a UI test fails
"""

from datetime import datetime
from pathlib import Path

import pytest
from selenium import webdriver

from api.api_client import ApiClient
from config.config import Config
from utils.data_loader import new_user
from utils.logger import get_logger

log = get_logger("conftest")
ROOT = Path(__file__).resolve().parent
SCREENSHOT_DIR = ROOT / "reports" / "screenshots"

# Ad / tracking hosts that slow the practice site down and cover buttons.
BLOCKED_HOSTS = [
    "googleads.g.doubleclick.net",
    "pagead2.googlesyndication.com",
    "tpc.googlesyndication.com",
    "fundingchoicesmessages.google.com",
    "adservice.google.com",
]


def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default=Config.BROWSER, help="chrome or firefox")
    parser.addoption("--headless", action="store_true", default=False, help="run browser without a window")


def _build_chrome(headless: bool):
    options = webdriver.ChromeOptions()
    if headless:
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-notifications")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    rules = ",".join(f"MAP {host} 127.0.0.1" for host in BLOCKED_HOSTS)
    options.add_argument(f"--host-resolver-rules={rules}")
    return webdriver.Chrome(options=options)  # Selenium Manager fetches the driver


def _build_firefox(headless: bool):
    options = webdriver.FirefoxOptions()
    if headless:
        options.add_argument("-headless")
    driver = webdriver.Firefox(options=options)
    driver.set_window_size(1920, 1080)
    return driver


@pytest.fixture
def driver(request):
    browser = request.config.getoption("--browser")
    headless = request.config.getoption("--headless")
    log.info(f"Starting {browser} (headless={headless}) for {request.node.name}")

    drv = _build_firefox(headless) if browser == "firefox" else _build_chrome(headless)
    drv.set_page_load_timeout(Config.PAGE_LOAD_TIMEOUT)
    yield drv

    log.info(f"Closing browser for {request.node.name}")
    drv.quit()


@pytest.fixture(scope="session")
def api_client():
    return ApiClient()


@pytest.fixture
def api_user(api_client):
    """Creates a user through the API (fast) and deletes it afterwards.
    Used by hybrid tests: set up data via API, check behaviour via UI."""
    user = new_user()
    resp = api_client.create_account(user)
    assert resp.response_code == 201, f"Setup failed: could not create user ({resp.message})"
    yield user
    api_client.delete_account(user["email"], user["password"])


@pytest.fixture
def registered_user():
    """The fixed login account from .env. Skips the test if not configured."""
    if not Config.TEST_EMAIL or not Config.TEST_PASSWORD:
        pytest.skip("TEST_EMAIL / TEST_PASSWORD not set in .env")
    return {"email": Config.TEST_EMAIL, "password": Config.TEST_PASSWORD, "name": Config.TEST_NAME}


# ---------- reporting hooks ----------
def pytest_html_report_title(report):
    report.title = "E-Commerce Test Automation Report - Yash Arya"


def pytest_configure(config):
    SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)
    # Shown in the "Environment" table of the HTML report (pytest-metadata comes with pytest-html)
    try:
        from pytest_metadata.plugin import metadata_key

        config.stash[metadata_key]["Project"] = "E-Commerce Test Automation Framework"
        config.stash[metadata_key]["Tester"] = "Yash Arya"
        config.stash[metadata_key]["Application"] = Config.BASE_URL
    except (ImportError, KeyError):
        pass


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when != "call":
        return
    if report.failed:
        log.error(f"FAILED: {item.nodeid}")
    elif report.passed:
        log.info(f"PASSED: {item.nodeid}")

    drv = item.funcargs.get("driver")
    if report.failed and drv is not None:
        stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        file_path = SCREENSHOT_DIR / f"{item.name}_{stamp}.png"
        drv.save_screenshot(str(file_path))
        log.error(f"Screenshot saved: {file_path}")

        html_plugin = item.config.pluginmanager.getplugin("html")
        if html_plugin is not None:
            extras = getattr(report, "extras", [])
            extras.append(html_plugin.extras.png(drv.get_screenshot_as_base64()))
            extras.append(html_plugin.extras.url(drv.current_url))
            report.extras = extras
