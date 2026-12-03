"""BasePage holds the helpers every page object needs.

Rules followed across the framework:
- No time.sleep(). Every interaction waits explicitly with WebDriverWait.
- Every action is logged, so a failed run can be traced step by step.
"""

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait

from config.config import Config
from utils.logger import get_logger


class BasePage:
    def __init__(self, driver, timeout: int = Config.EXPLICIT_WAIT):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)
        self.log = get_logger(self.__class__.__name__)

    # ---------- navigation ----------
    def open(self, path: str = ""):
        url = f"{Config.BASE_URL}{path}"
        self.log.info(f"Opening {url}")
        self.driver.get(url)
        self.dismiss_ads()
        return self

    @property
    def title(self) -> str:
        return self.driver.title

    @property
    def current_url(self) -> str:
        return self.driver.current_url

    # ---------- element helpers ----------
    def find(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_all(self, locator):
        self.wait.until(EC.presence_of_all_elements_located(locator))
        return self.driver.find_elements(*locator)

    def click(self, locator):
        self.log.info(f"Clicking {locator}")
        element = self.wait.until(EC.element_to_be_clickable(locator))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        try:
            element.click()
        except Exception:
            # An ad iframe or sticky banner can cover the element. Fall back to a JS click.
            self.log.warning(f"Normal click intercepted on {locator}, using JS click")
            self.driver.execute_script("arguments[0].click();", element)

    def type(self, locator, text: str):
        self.log.info(f"Typing into {locator}")
        element = self.find(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator) -> str:
        return self.find(locator).text.strip()

    def is_visible(self, locator, timeout: int = 5) -> bool:
        try:
            WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    def select_by_text(self, locator, text: str):
        self.log.info(f"Selecting '{text}' in {locator}")
        Select(self.find(locator)).select_by_visible_text(text)

    def select_by_value(self, locator, value: str):
        self.log.info(f"Selecting value '{value}' in {locator}")
        Select(self.find(locator)).select_by_value(value)

    def hover(self, locator):
        ActionChains(self.driver).move_to_element(self.find(locator)).perform()

    # ---------- flaky-test protection ----------
    def dismiss_ads(self):
        """The practice site shows Google vignette ads that cover buttons.
        Remove ad iframes and close the full-page vignette if present.
        (Ad domains are also blocked at browser level in conftest.py.)"""
        removed = self.driver.execute_script(
            """
            let count = 0;
            document.querySelectorAll('iframe[id^="aswift"], ins.adsbygoogle, #ad_position_box')
                .forEach(el => { el.remove(); count++; });
            return count;
            """
        )
        if removed:
            self.log.warning(f"Removed {removed} ad element(s) from the page")
        if "#google_vignette" in self.driver.current_url:
            self.log.warning("Google vignette ad detected, reloading page without it")
            self.driver.get(self.driver.current_url.replace("#google_vignette", ""))
