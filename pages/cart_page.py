from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class CartPage(BasePage):
    ROWS = (By.CSS_SELECTOR, "#cart_info_table tbody tr")
    ITEM_NAMES = (By.CSS_SELECTOR, "#cart_info_table .cart_description h4 a")
    EMPTY_CART = (By.ID, "empty_cart")
    PROCEED_TO_CHECKOUT = (By.CSS_SELECTOR, "a.check_out")
    CHECKOUT_LOGIN_LINK = (By.CSS_SELECTOR, "#checkoutModal a[href='/login']")

    def load(self):
        return self.open("/view_cart")

    def item_names(self) -> list[str]:
        if self.is_empty():
            return []
        return [el.text.strip() for el in self.find_all(self.ITEM_NAMES)]

    def quantity_of(self, product_id: int) -> int:
        locator = (By.CSS_SELECTOR, f"#product-{product_id} .cart_quantity button")
        return int(self.get_text(locator))

    def remove_item(self, product_id: int):
        row = (By.ID, f"product-{product_id}")
        self.click((By.CSS_SELECTOR, f"#product-{product_id} a.cart_quantity_delete"))
        self.wait.until(EC.invisibility_of_element_located(row))

    def is_empty(self) -> bool:
        return self.is_visible(self.EMPTY_CART, timeout=2)

    def proceed_to_checkout(self):
        self.click(self.PROCEED_TO_CHECKOUT)
