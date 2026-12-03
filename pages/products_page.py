from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class ProductsPage(BasePage):
    PAGE_TITLE = (By.CSS_SELECTOR, ".features_items h2.title")
    SEARCH_INPUT = (By.ID, "search_product")
    SEARCH_BUTTON = (By.ID, "submit_search")
    PRODUCT_NAMES = (By.CSS_SELECTOR, ".features_items .productinfo p")
    VIEW_PRODUCT_LINKS = (By.CSS_SELECTOR, ".features_items a[href^='/product_details/']")

    # Category sidebar
    WOMEN_CATEGORY = (By.CSS_SELECTOR, "a[href='#Women']")
    WOMEN_DRESS = (By.CSS_SELECTOR, "#Women a[href='/category_products/1']")

    # Add-to-cart modal
    CART_MODAL = (By.ID, "cartModal")
    CONTINUE_SHOPPING = (By.CSS_SELECTOR, "#cartModal button.close-modal")
    VIEW_CART_IN_MODAL = (By.CSS_SELECTOR, "#cartModal a[href='/view_cart']")

    # Product details page
    DETAIL_NAME = (By.CSS_SELECTOR, ".product-information h2")
    DETAIL_INFO = (By.CSS_SELECTOR, ".product-information p")
    DETAIL_PRICE = (By.CSS_SELECTOR, ".product-information span span")

    def load(self):
        return self.open("/products")

    def heading(self) -> str:
        return self.get_text(self.PAGE_TITLE)

    def search(self, term: str):
        self.type(self.SEARCH_INPUT, term)
        self.click(self.SEARCH_BUTTON)

    def result_names(self) -> list[str]:
        return [el.text.strip() for el in self.find_all(self.PRODUCT_NAMES)]

    def open_product(self, index: int = 0):
        links = self.find_all(self.VIEW_PRODUCT_LINKS)
        self.driver.execute_script("arguments[0].click();", links[index])
        self.dismiss_ads()

    def product_details(self) -> dict:
        info = [p.text for p in self.find_all(self.DETAIL_INFO)]
        details = {"name": self.get_text(self.DETAIL_NAME), "price": self.get_text(self.DETAIL_PRICE)}
        for line in info:
            if ":" in line:
                key, value = line.split(":", 1)
                details[key.strip().lower()] = value.strip()
        return details

    def open_women_dress_category(self):
        self.click(self.WOMEN_CATEGORY)
        self.click(self.WOMEN_DRESS)
        self.dismiss_ads()

    def add_to_cart(self, product_id: int, view_cart: bool = False):
        """Adds a product from a listing page using its data-product-id."""
        locator = (By.CSS_SELECTOR, f".productinfo a.add-to-cart[data-product-id='{product_id}']")
        self.click(locator)
        self.find(self.CART_MODAL)
        if view_cart:
            self.click(self.VIEW_CART_IN_MODAL)
        else:
            self.click(self.CONTINUE_SHOPPING)
