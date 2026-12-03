from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class SignupPage(BasePage):
    """'Enter Account Information' form shown after the first signup step."""

    HEADING = (By.XPATH, "//b[normalize-space()='Enter Account Information']")
    TITLE_MR = (By.ID, "id_gender1")
    PASSWORD = (By.CSS_SELECTOR, "input[data-qa='password']")
    DAYS = (By.CSS_SELECTOR, "select[data-qa='days']")
    MONTHS = (By.CSS_SELECTOR, "select[data-qa='months']")
    YEARS = (By.CSS_SELECTOR, "select[data-qa='years']")
    NEWSLETTER = (By.ID, "newsletter")
    FIRST_NAME = (By.CSS_SELECTOR, "input[data-qa='first_name']")
    LAST_NAME = (By.CSS_SELECTOR, "input[data-qa='last_name']")
    COMPANY = (By.CSS_SELECTOR, "input[data-qa='company']")
    ADDRESS = (By.CSS_SELECTOR, "input[data-qa='address']")
    ADDRESS2 = (By.CSS_SELECTOR, "input[data-qa='address2']")
    COUNTRY = (By.CSS_SELECTOR, "select[data-qa='country']")
    STATE = (By.CSS_SELECTOR, "input[data-qa='state']")
    CITY = (By.CSS_SELECTOR, "input[data-qa='city']")
    ZIPCODE = (By.CSS_SELECTOR, "input[data-qa='zipcode']")
    MOBILE = (By.CSS_SELECTOR, "input[data-qa='mobile_number']")
    CREATE_ACCOUNT = (By.CSS_SELECTOR, "button[data-qa='create-account']")

    ACCOUNT_CREATED = (By.CSS_SELECTOR, "h2[data-qa='account-created']")
    CONTINUE = (By.CSS_SELECTOR, "a[data-qa='continue-button']")

    def is_loaded(self) -> bool:
        return self.is_visible(self.HEADING)

    def fill_account_details(self, user: dict):
        self.click(self.TITLE_MR)
        self.type(self.PASSWORD, user["password"])
        self.select_by_value(self.DAYS, user["birth_date"])
        self.select_by_text(self.MONTHS, user["birth_month_name"])
        self.select_by_value(self.YEARS, user["birth_year"])
        self.click(self.NEWSLETTER)
        self.type(self.FIRST_NAME, user["firstname"])
        self.type(self.LAST_NAME, user["lastname"])
        self.type(self.COMPANY, user["company"])
        self.type(self.ADDRESS, user["address1"])
        self.type(self.ADDRESS2, user["address2"])
        self.select_by_text(self.COUNTRY, user["country"])
        self.type(self.STATE, user["state"])
        self.type(self.CITY, user["city"])
        self.type(self.ZIPCODE, user["zipcode"])
        self.type(self.MOBILE, user["mobile_number"])

    def create_account(self) -> bool:
        self.click(self.CREATE_ACCOUNT)
        return self.is_visible(self.ACCOUNT_CREATED, timeout=10)

    def continue_after_creation(self):
        self.click(self.CONTINUE)
        self.dismiss_ads()
