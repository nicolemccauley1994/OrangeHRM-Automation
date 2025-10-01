import pytest
import os
from datetime import datetime
from pytest_html import extras

# Make sure screenshots folder exists
os.makedirs("screenshots", exist_ok=True)

@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):
    """
    Hook to capture screenshot if a test fails.
    """
    outcome = yield
    report = outcome.get_result()

    # Only capture failures in the actual test call (not setup/teardown)
    if report.when == "call" and report.failed:
        # Get the Playwright page fixture
        page = item.funcargs.get("page", None)
        if page:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            file_name = f"screenshots/{item.name}_{timestamp}.png"
            page.screenshot(path=file_name)
            # Attach screenshot to pytest-html report
            if hasattr(report, "extra"):
                report.extra.append(extras.image(file_name))
