"""
Base Page Object Model class
"""
from utils.web_driver_extension import DriverEX
from appium.webdriver.common.appiumby import AppiumBy
import logging

logger = logging.getLogger(__name__)


class BasePage:
    """Base page class with common methods for all pages"""

    def __init__(self, driver):
        self.driver = driver

    def find_element(self, locator):
        """Find single element with explicit wait"""
        return DriverEX.search_element(self.driver, locator)

    def find_elements(self, locator):
        """Find multiple elements"""
        return DriverEX.search_elements(self.driver, locator, wait_if_empty=True)

    def click(self, locator):
        """Click on element"""
        DriverEX.force_click(self.driver, by=locator)
        logger.info(f"Clicked on element: {locator}")

    def send_keys(self, locator, text):
        """Send keys to element"""
        DriverEX.send_keys_auto(self.driver, locator, text)
        logger.info(f"Entered text '{text}' into element: {locator}")

    def get_text(self, locator):
        """Get text from element"""
        return DriverEX.get_element_text(self.driver, locator)

    def is_displayed(self, locator):
        """Check if element is displayed"""
        try:
            element = self.find_element(locator)
            return element.is_displayed()
        except:
            return False

    def scroll_to_element_by_text(self, text):
        """Scroll to element by text"""
        DriverEX.scroll_to_element(self.driver, text=text)

    def press_enter(self):
        """Press Enter key"""
        DriverEX.press_keycode(self.driver, 66)

    def press_back(self):
        """Press Back button"""
        DriverEX.press_keycode(self.driver, 4)