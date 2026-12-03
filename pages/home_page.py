from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class HomePage(BasePage):
    LOGO = (By.CSS_SELECTOR, "div.logo img")
    NAV_LOGIN = (By.CSS_SELECTOR, "a[href='/login']")
    NAV_PRODUCTS = (By.CSS_SELECTOR, "a[href='/products']")
    NAV_CART = (By.CSS_SELECTOR, "ul.nav a[href='/view_cart']")
    NAV_LOGOUT = (By.CSS_SELECTOR, "a[href='/logout']")
    NAV_DELETE_ACCOUNT = (By.CSS_SELECTOR, "a[href='/delete_account']")
    LOGGED_IN_AS = (By.XPATH, "//a[contains(., 'Logged in as')]")
    ACCOUNT_DELETED = (By.CSS_SELECTOR, "h2[data-qa='account-deleted']")

    def load(self):
        return self.open("/")

    def is_loaded(self) -> bool:
        return self.is_visible(self.LOGO)

    def go_to_login(self):
        self.click(self.NAV_LOGIN)

    def go_to_products(self):
        self.click(self.NAV_PRODUCTS)
        self.dismiss_ads()

    def go_to_cart(self):
        self.click(self.NAV_CART)

    def logged_in_user(self) -> str:
        """Returns the name after 'Logged in as', or '' if not logged in."""
        if not self.is_visible(self.LOGGED_IN_AS):
            return ""
        return self.get_text(self.LOGGED_IN_AS).replace("Logged in as", "").strip()

    def logout(self):
        self.click(self.NAV_LOGOUT)

    def delete_account(self) -> bool:
        self.click(self.NAV_DELETE_ACCOUNT)
        return self.is_visible(self.ACCOUNT_DELETED)
