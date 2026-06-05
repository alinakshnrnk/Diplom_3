from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from helpers.config import BASE_URL
from locators.locators import IngredientModalLocators


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def open(self, path=""):
        self.driver.get(f"{BASE_URL}{path}")
        self._wait_overlay_gone()

    def navigate_to(self, url):
        """Переход по абсолютному URL с ожиданием исчезновения оверлея."""
        self.driver.get(url)
        self._wait_overlay_gone()

    def _wait_overlay_gone(self, timeout=5):
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.invisibility_of_element_located(IngredientModalLocators.MODAL_OVERLAY)
            )
        except Exception:
            pass

    def find(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    def find_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))

    def find_all(self, locator):
        self.wait.until(EC.presence_of_all_elements_located(locator))
        return self.driver.find_elements(*locator)

    def click(self, locator):
        self._wait_overlay_gone()
        el = self.find_clickable(locator)
        self.driver.execute_script("arguments[0].click();", el)

    def type_text(self, locator, text):
        element = self.find_clickable(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator):
        return self.find_visible(locator).text

    def is_visible(self, locator, timeout=10):
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except Exception:
            return False

    def wait_url_contains(self, path):
        self.wait.until(EC.url_contains(path))

    def wait_url_equals(self, url, timeout=15):
        """Ожидание точного соответствия текущего URL (без завершающего слэша)."""
        WebDriverWait(self.driver, timeout).until(
            lambda d: d.current_url.rstrip("/") == url.rstrip("/")
        )

    def get_current_url(self):
        return self.driver.current_url

    def execute_js(self, script, *args):
        """Выполнение JavaScript-кода через драйвер."""
        return self.driver.execute_script(script, *args)

    def wait_until(self, condition, timeout=15):
        """Ожидание произвольного условия с заданным таймаутом."""
        return WebDriverWait(self.driver, timeout).until(condition)
