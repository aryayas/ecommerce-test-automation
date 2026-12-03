from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    DELIVERY_ADDRESS = (By.ID, "address_delivery")
    REVIEW_ITEMS = (By.CSS_SELECTOR, "#cart_info .cart_description h4 a")
    COMMENT = (By.CSS_SELECTOR, "textarea[name='message']")
    PLACE_ORDER = (By.CSS_SELECTOR, "a[href='/payment']")

    # Payment page
    NAME_ON_CARD = (By.CSS_SELECTOR, "input[data-qa='name-on-card']")
    CARD_NUMBER = (By.CSS_SELECTOR, "input[data-qa='card-number']")
    CVC = (By.CSS_SELECTOR, "input[data-qa='cvc']")
    EXPIRY_MONTH = (By.CSS_SELECTOR, "input[data-qa='expiry-month']")
    EXPIRY_YEAR = (By.CSS_SELECTOR, "input[data-qa='expiry-year']")
    PAY_BUTTON = (By.CSS_SELECTOR, "button[data-qa='pay-button']")
    ORDER_PLACED = (By.CSS_SELECTOR, "h2[data-qa='order-placed']")

    def delivery_address_text(self) -> str:
        return self.get_text(self.DELIVERY_ADDRESS)

    def review_item_names(self) -> list[str]:
        return [el.text.strip() for el in self.find_all(self.REVIEW_ITEMS)]

    def place_order(self, comment: str = "Automated test order - please ignore"):
        self.type(self.COMMENT, comment)
        self.click(self.PLACE_ORDER)
        self.dismiss_ads()

    def pay(self, card: dict) -> bool:
        """Uses the site's dummy payment form. Only test card values are used."""
        self.type(self.NAME_ON_CARD, card["name_on_card"])
        self.type(self.CARD_NUMBER, card["card_number"])
        self.type(self.CVC, card["cvc"])
        self.type(self.EXPIRY_MONTH, card["expiry_month"])
        self.type(self.EXPIRY_YEAR, card["expiry_year"])
        self.click(self.PAY_BUTTON)
        return self.is_visible(self.ORDER_PLACED, timeout=10)
