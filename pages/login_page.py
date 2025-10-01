# pages/login_page.py
from utilities.config import Config
from pages.base_page import BasePage
from playwright.sync_api import Page, expect

class LoginPage(BasePage):
    """
    Page Object Model for OrangeHRM login page.
    Inherits BasePage for common wait/click/fill methods.
    """

    def __init__(self, page):
        super().__init__(page)  # Initialize BasePage
        # Locators
        self.username_input = "//input[@placeholder='Username']"
        self.password_input = "//input[@placeholder='Password']"
        self.login_button = "//button[normalize-space()='Login']"
        self.dashboard_header = "//h6[normalize-space()='Dashboard']"
        self.error_message_box = "//div[@class='oxd-alert-content oxd-alert-content--error']"  

    def navigate(self):
        """Navigate to the login page URL."""
        self.page.goto(Config.BASE_URL)

    def login(self, username: str, password: str):
        """Fill username, password, and click login with waits."""
        self.wait_and_fill(self.username_input, username)
        self.wait_and_fill(self.password_input, password)
        self.wait_and_click(self.login_button)
        expect(self.page.locator(self.dashboard_header)).to_be_visible(timeout=5000)  # waits up to 10s

    def get_error_message(self) -> str:
        """
        Wait for and return the text of the error message if login fails.
        """
        error_locator = self.page.locator(self.error_message_box)
        error_locator.wait_for(state="visible", timeout=5000)  # wait until it appears
        return error_locator.text_content()
