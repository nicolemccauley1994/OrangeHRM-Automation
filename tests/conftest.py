import pytest
from playwright.sync_api import sync_playwright
from pages.login_page import LoginPage
from utilities.config import Config


# ----------------------------
# Browser fixture
# ----------------------------
@pytest.fixture(scope="session")
def browser():
    """
    Starts a Playwright browser instance for the test session.
    Scope=session means the same browser is reused across all tests.
    """
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)  # set to True if you want headless
        yield browser
        browser.close()


# ----------------------------
# Page fixture
# ----------------------------
@pytest.fixture(scope="function")
def page(browser):
    """
    Creates a new browser context and page for each test function.
    This ensures tests do not leak state between each other.
    """
    context = browser.new_context()
    page = context.new_page()
    yield page
    context.close()


# ----------------------------
# Login fixture
# ----------------------------
@pytest.fixture
def login(page):
    """
    Logs in to OrangeHRM before running a test.
    Any test that uses 'login' will automatically be logged in.
    """
    login_page = LoginPage(page)
    login_page.navigate()  # go to login page
    login_page.login(Config.VALID_USERNAME, Config.VALID_PASSWORD)
    yield
