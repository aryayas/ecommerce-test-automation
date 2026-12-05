# E-Commerce Test Automation Framework

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Selenium](https://img.shields.io/badge/Selenium-4-green)
![PyTest](https://img.shields.io/badge/PyTest-8-yellow)
![Postman](https://img.shields.io/badge/Postman-API%20tests-orange)
![CI](https://github.com/aryayas/ecommerce-test-automation/actions/workflows/tests.yml/badge.svg)

A UI and REST API test automation framework for an e-commerce website, built with
**Python, Selenium WebDriver, PyTest and Postman** using the **Page Object Model**.

The application under test is [automationexercise.com](https://automationexercise.com),
a public practice store with a full shopping flow (signup, login, products, cart, checkout)
and a public REST API. The same store is tested from the browser and from the API.

**Author:** Yash Arya · [GitHub @aryayas](https://github.com/aryayas)

---

## What it covers

| Area | Details |
|------|---------|
| UI tests (Selenium) | 18 scenarios: home, login, logout, signup, search, product details, categories, cart, end-to-end checkout |
| API tests (Python `requests`) | 12+ scenarios across all 14 public endpoints: status codes, messages, response fields, response time, account lifecycle |
| API tests (Postman) | Collection of 14 requests with test scripts, chained using environment variables |
| Test suites | `smoke` (critical path, ~3 min) and `regression` (full suite) using PyTest markers |
| Reports | `pytest-html` report with a screenshot embedded for every failed UI test; Newman HTML report for Postman |
| Logging | Every page action and API call written to `logs/test_run.log` |
| Bug tracking | Bugs logged as GitHub Issues with severity and priority labels; known bugs kept as `xfail` tests |
| CI | GitHub Actions runs API tests and headless UI smoke tests on every push |

## Framework design

```
Tests (tests/ui, tests/api)        -> only steps + assertions, no locators
   │
   ├── Page Objects (pages/)       -> one class per screen, locators + actions
   │       └── BasePage            -> explicit waits, logging, ad handling
   ├── ApiClient (api/)            -> requests wrapper, parses body, logs each call
   ├── Fixtures (conftest.py)      -> driver, api_client, api_user, screenshot hook
   ├── Config (config/, .env)      -> URLs, credentials, timeouts
   └── Test data (test_data/, Faker)
```

Key decisions:

- **Page Object Model.** If a locator changes on the site, it is fixed in one page class, not in every test.
- **Explicit waits only.** `BasePage` wraps every action in `WebDriverWait`; there is no `time.sleep()` anywhere.
- **API for setup, UI for checks.** The `api_user` fixture creates an account through the API in under a second and deletes it after the test. UI tests like checkout use it instead of filling the signup form every time.
- **Flaky test handling.** The site shows full-page ads that block clicks. Ad hosts are blocked in Chrome options, and `BasePage.dismiss_ads()` removes ad frames, so the suite stays stable.
- **Secrets out of code.** Test credentials live in a git-ignored `.env` file locally and in GitHub Secrets for CI.

## Project structure

```
ecommerce-test-automation/
├── .github/
│   ├── ISSUE_TEMPLATE/bug_report.md   # bug template with severity + priority
│   ├── pull_request_template.md
│   └── workflows/tests.yml            # GitHub Actions CI
├── api/api_client.py                  # REST API client
├── config/config.py                   # reads .env
├── pages/                             # Page Object Model
│   ├── base_page.py
│   ├── home_page.py
│   ├── login_page.py
│   ├── signup_page.py
│   ├── products_page.py
│   ├── cart_page.py
│   └── checkout_page.py
├── tests/
│   ├── ui/                            # Selenium tests
│   └── api/                           # API tests
├── postman/                           # Postman collection + environment
├── test_data/users.json
├── utils/                             # logger, test data helpers
├── docs/
│   ├── test_scenarios.md              # every scenario mapped to its test
│   └── bug_reports.md                 # bugs found, severity and priority
├── conftest.py
├── pytest.ini
├── requirements.txt
└── .env.example
```

## Setup

**Requirements:** Python 3.10+, Google Chrome, Git. (Node.js only if you want to run Postman tests from the command line.)

```bash
git clone https://github.com/aryayas/ecommerce-test-automation.git
cd ecommerce-test-automation

python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate

pip install -r requirements.txt
```

Create your `.env` file:

```bash
cp .env.example .env      # Windows: copy .env.example .env
```

Then register one account manually on automationexercise.com and put its email,
password and name in `.env`. Tests that need it are skipped if it is missing.

Selenium 4 downloads the matching ChromeDriver automatically.

## Running tests

| Command | What it runs |
|---------|--------------|
| `pytest` | Everything |
| `pytest -m smoke` | Smoke suite only |
| `pytest -m regression` | Full regression suite |
| `pytest -m api` | API tests only (no browser, about 30 seconds) |
| `pytest -m ui --headless` | UI tests without opening a browser window |
| `pytest -m "smoke and ui"` | UI smoke tests |
| `pytest --browser firefox` | Run UI tests on Firefox |
| `pytest tests/ui/test_cart.py` | One file |
| `pytest -k checkout` | Tests whose name contains "checkout" |

![Sample HTML test report](docs/images/report.png)

After every run:

- HTML report: `reports/report.html` (open in a browser)
- Screenshots of failed UI tests: `reports/screenshots/`
- Log file: `logs/test_run.log`

### Postman

Import both files from `postman/` into Postman and run the collection with the Collection Runner.
The **Accounts** folder is chained: it creates a user, reads it, updates it, verifies login, deletes it,
and confirms it is gone.

From the command line with Newman:

```bash
npm install -g newman newman-reporter-htmlextra
newman run postman/AutomationExercise.postman_collection.json \
  -e postman/AutomationExercise.postman_environment.json \
  -r cli,htmlextra --reporter-htmlextra-export reports/postman_report.html
```

## Bugs found

Full details in [docs/bug_reports.md](docs/bug_reports.md) and the
[Issues tab](https://github.com/aryayas/ecommerce-test-automation/issues).

| ID | Bug | Severity | Priority |
|----|-----|----------|----------|
| BUG-001 | API returns HTTP 200 for errors; real code only in the body | Major | P2 |
| BUG-002 | Full-page ads cover buttons and block checkout | Major | P1 |
| BUG-003 | API serves JSON with Content-Type text/html | Minor | P3 |

Known bugs stay in the suite as `xfail` tests, so they show up in every report until fixed.

## CI

`.github/workflows/tests.yml` runs on every push and pull request to `main`:

1. API tests
2. UI smoke tests in headless Chrome

Reports, screenshots and logs are uploaded as build artifacts. For the login tests to run in CI,
add `TEST_EMAIL`, `TEST_PASSWORD` and `TEST_NAME` under **Settings → Secrets and variables → Actions**.

## Possible next steps

- Run tests in parallel with `pytest-xdist`
- Cross-browser runs on Selenium Grid
- Schema validation of API responses

## Author

**Yash Arya**
GitHub: [@aryayas](https://github.com/aryayas)
Email: yasharya165@gmail.com
