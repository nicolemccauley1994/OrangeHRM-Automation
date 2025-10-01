# pages/base_page.py
from playwright.sync_api import Page
import os
import datetime

class BasePage:
    """Common methods for all page objects."""

    def __init__(self, page: Page):
        self.page = page

    def wait_and_fill(self, selector: str, text: str, timeout: int = 5000):
        """
        Wait for an element to be visible and then fill it.
        """
        self.page.locator(selector).wait_for(state="visible", timeout=timeout)
        self.page.fill(selector, text)

    def wait_and_click(self, selector: str, timeout: int = 5000):
        """
        Wait for an element to be visible and then click it.
        """
        self.page.locator(selector).wait_for(state="visible", timeout=timeout)
        self.page.click(selector)

    def wait_for_text(self, selector: str, timeout: int = 5000) -> str:
        """
        Wait for an element to be visible and return its text content.
        """
        self.page.locator(selector).wait_for(state="visible", timeout=timeout)
        return self.page.locator(selector).text_content()
    

    def take_screenshot(self, name: str) -> str:
        """
        Take a screenshot and save it to the 'screenshots' folder.
        Includes timestamp in the filename to avoid overwrites.

        Args:
            name (str): The test name or identifier for the screenshot.

        Returns:
            str: Path to the saved screenshot.
        """
        screenshot_dir = "screenshots"
        os.makedirs(screenshot_dir, exist_ok=True)
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        path = os.path.join(screenshot_dir, f"{name}_{timestamp}.png")
        self.page.screenshot(path=path)
        return path

