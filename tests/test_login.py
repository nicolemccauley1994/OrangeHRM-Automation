# Import pytest
import pytest
from pages.login_page import LoginPage
from utilities.config import Config

# ----------------------------
# Test: Successful login
# ----------------------------
def test_login_success(page):
    login_page = LoginPage(page)
    login_page.navigate()

    try:
        login_page.login(Config.VALID_USERNAME, Config.VALID_PASSWORD)
        # Wait for dashboard URL
        page.wait_for_url("**/dashboard/index", timeout=5000)
        login_page.take_screenshot("test_login_success_pass")
    except Exception as e:
        login_page.take_screenshot("test_login_success_fail")
        raise e


# # ----------------------------
# # Test: Invalid username
# # ----------------------------
# def test_login_invalid_username(page):
#     login_page = LoginPage(page)
#     login_page.navigate()
#     login_page.login(Config.INVALID_USERNAME, Config.VALID_PASSWORD)

#     try:
#         error_msg = login_page.get_error_message()  # Centralized error locator
#         assert "Invalid credentials" in error_msg
#         login_page.take_screenshot("test_login_invalid_username_pass")
#     except Exception as e:
#         login_page.take_screenshot("test_login_invalid_username_fail")
#         raise AssertionError(f"Invalid username test failed. Screenshot captured.") from e


# # ----------------------------
# # Test: Invalid password
# # ----------------------------
# def test_login_invalid_password(page):
#     login_page = LoginPage(page)
#     login_page.navigate()
#     login_page.login(Config.VALID_USERNAME, Config.INVALID_PASSWORD)

#     try:
#         error_msg = login_page.get_error_message()
#         assert "Invalid credentials" in error_msg
#         login_page.take_screenshot("test_login_invalid_password_pass")
#     except Exception as e:
#         login_page.take_screenshot("test_login_invalid_password_fail")
#         raise AssertionError(f"Invalid password test failed. Screenshot captured.") from e


# # ----------------------------
# # Test: Empty username/password
# # ----------------------------
# def test_login_empty_fields(page):
#     login_page = LoginPage(page)
#     login_page.navigate()
#     login_page.login("", "")

#     try:
#         error_msg = login_page.get_error_message()
#         assert "Username is required" in error_msg
#         login_page.take_screenshot("test_login_empty_fields_pass")
#     except Exception as e:
#         login_page.take_screenshot("test_login_empty_fields_fail")
#         raise AssertionError(f"Empty fields test failed. Screenshot captured.") from e
