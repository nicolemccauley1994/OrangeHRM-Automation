import pytest
import logging
import time
from pages.time_page import TimePage
from utilities.data_loader import load_json
from datetime import datetime
import os
import base64

# ----------------------------
# Configure logging
# ----------------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[logging.StreamHandler()]
)

# ----------------------------
# Load test data
# ----------------------------
data = load_json("time_data.json")

# ----------------------------
# Pytest HTML reporting integration
# ----------------------------
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Hook to capture screenshots on test failure and attach them to pytest-html report.
    """
    outcome = yield
    rep = outcome.get_result()
    
    if rep.when == "call" and rep.failed:
        page = item.funcargs.get("page", None)
        if page:
            screenshot_dir = "screenshots"
            os.makedirs(screenshot_dir, exist_ok=True)
            screenshot_path = os.path.join(screenshot_dir, f"{item.name}.png")
            page.screenshot(path=screenshot_path)
            logging.error(f"Test failed: screenshot saved to {screenshot_path}")
            
            # Attach screenshot to pytest-html
            if "pytest_html" in item.config.pluginmanager.list_name_plugin():
                extra = getattr(rep, "extra", [])
                with open(screenshot_path, "rb") as f:
                    encoded = base64.b64encode(f.read()).decode("utf-8")
                    extra.append(pytest_html.extras.image(encoded, mime_type="image/png"))
                rep.extra = extra

# ----------------------------
# Test class for Time module
# ----------------------------

@pytest.mark.usefixtures("login")
class TestTimeModule:

#     # ----------------------------
#     # Punch In / Punch Out
#     @pytest.mark.parametrize("record", data["attendance"])
#     def test_attendance(self, page, record):
#         logging.info(f"Starting attendance test: {record['action']}")
#         time_page = TimePage(page)

#         # Use description and time from JSON
#         description = record["description"]
#         current_time = record.get("time", datetime.now().strftime("%H:%M"))

#         try:
#             if record["action"] == "punch_in":
#                 logging.info(f"Punching in with description: {description}")
#                 time_page.punch_in(description=description, time=current_time)
#             elif record["action"] == "punch_out":
#                 logging.info(f"Punching out with description: {description}")
#                 time_page.punch_out(description=description, time=current_time)
#             else:
#                 logging.info(f"No punch action for: {record['action']} — exiting test as passed.")
#             return
#         except Exception as e:
#             logging.exception(f"Error during punch action: {e}")
#             raise

#         finally:
#             # Pause to observe the UI
#             logging.info("Pausing for 10 seconds to observe the result...")
#             time.sleep(10)

#         message = time_page.get_message()
#         logging.info(f"Expected: '{record['expected_message']}', Actual: '{message}'")


    # ----------------------------
    # Edit Punch
    # ----------------------------
    # @pytest.mark.parametrize("record", data["attendance"])
    # def test_edit_punch(self, page, record):
    #     if "edit" not in record["description"]:
    #         return

    #     logging.info(f"Editing punch record: {record['description']}")
    #     time_page = TimePage(page)
    #     new_description = f"Edited - {record['description']}"
    #     time_page.update_punch(description=record["description"], new_description=new_description, new_time=record["time"])

    #     message = time_page.get_edit_message()
    #     logging.info(f"Edit result: {message}")
    #     assert record["expected_message"] in message

    # ----------------------------
    # Delete Punch
    # ----------------------------
    @pytest.mark.parametrize("record", data["attendance"])
    def test_delete_punch(self, page, record):
        if "delete" not in record["description"].lower():
            # Skip records that are not intended for deletion
            return

        logging.info(f"Deleting punch record: {record['description']}")
        time_page = TimePage(page)

        # Perform deletion
        time_page.delete_punch(description=record["description"])

        # Optional: get the success message if your app shows a toast
        message = time_page.get_delete_message()
        logging.info(f"Delete result: {message}")

        # Assert the deletion was successful
        assert record["expected_message"] in message


    # # ----------------------------
    # # Timesheet tests
    # # ----------------------------
    # @pytest.mark.parametrize("record", data["timesheets"])
    # def test_timesheets(self, page, record):
    #     logging.info(f"Starting timesheet test for employee: {record['employee']}")
    #     time_page = TimePage(page)
    #     time_page.navigate_to_timesheets()

    #     try:
    #         time_page.add_timesheet(
    #             employee=record["employee"],
    #             from_date=record["from_date"],
    #             to_date=record["to_date"]
    #         )
    #     except Exception as e:
    #         logging.exception(f"Error adding timesheet: {e}")
    #         raise

    #     message = time_page.get_message()
    #     logging.info(f"Expected: '{record['expected_message']}', Actual: '{message}'")
    #     assert record["expected_message"] in message, f"Timesheet test failed for employee '{record['employee']}'"

    # # ----------------------------
    # # Report viewing test
    # # ----------------------------
    # def test_view_reports(self, page):
    #     logging.info("Starting view report test")
    #     time_page = TimePage(page)
    #     time_page.navigate_to_reports()

    #     today = datetime.today().strftime("%Y-%m-%d")
    #     try:
    #         time_page.view_report(employee="John Smith", from_date=today, to_date=today)
    #     except Exception as e:
    #         logging.exception(f"Error viewing report: {e}")
    #         raise

    #     row_count = page.locator("table#resultTable tr").count()
    #     logging.info(f"Report row count: {row_count}")
    #     assert row_count > 0, "Report table is empty"

    # # ----------------------------
    # # Negative test: attendance without login
    # # ----------------------------
    # def test_attendance_without_login(self, page):
    #     logging.info("Starting attendance without login test")
    #     time_page = TimePage(page)
    #     time_page.navigate_to_attendance()
    #     logging.info(f"Current URL: {page.url}")
    #     assert "login" in page.url.lower(), "User should be redirected to login page"
