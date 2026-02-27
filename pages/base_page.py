from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utilities.logger import get_logger
from utilities.config_reader import get_config_value

class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.logger = get_logger()
        self.timeout = int(get_config_value("timeout"))

    def wait_for_element(self, locator):
        self.logger.info(f"Waiting for element: {locator}")
        return WebDriverWait(self.driver, self.timeout).until(
            EC.visibility_of_element_located(locator)
        )

    def click(self, locator):
        self.logger.info(f"Clicking on element: {locator}")
        element = self.wait_for_element(locator)
        element.click()

    def send_keys(self, locator, text):
        self.logger.info(f"Entering text '{text}' into element: {locator}")
        element = self.wait_for_element(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator):
        self.logger.info(f"Getting text from element: {locator}")
        element = self.wait_for_element(locator)
        return element.text

    def get_title(self):
        self.logger.info("Fetching page title")
        return self.driver.title

    def is_element_visible(self, locator):
        try:
            self.wait_for_element(locator)
            self.logger.info(f"Element visible: {locator}")
            return True
        except:
            self.logger.error(f"Element NOT visible: {locator}")
            return False