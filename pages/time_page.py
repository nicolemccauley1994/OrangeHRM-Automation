from playwright.sync_api import Page

import time

class TimePage:
    """
    Page Object Model (POM) for OrangeHRM Time module.
    Includes Attendance, Timesheets, and Reports.
    """

    def __init__(self, page: Page):
        self.page = page

        # ----------------------------
        # Menu locators
        # ----------------------------
        self.time_module = page.locator("//span[normalize-space()='Time']")
        self.attendance_menu = page.locator("//span[normalize-space()='Attendance']")
        self.timesheets_menu = page.locator("//span[normalize-space()='Timesheets']")
        self.reports_menu = page.locator("//span[normalize-space()='Reports']")

        self.punch_sub_menu = page.locator("//a[normalize-space()='Punch In/Out']")
        self.my_records_sub_menu = page.locator("//a[normalize-space()='My Records']")

        # ----------------------------
        # Attendance locators
        # ----------------------------
       
        self.description_field = page.locator("//textarea[@placeholder='Type here']")
        self.time_field = page.locator("//input[@placeholder='hh:mm']")
        self.punch_in_button = page.locator("//button[normalize-space()='In']")
        self.punch_out_button = page.locator("//button[normalize-space()='Out']")
        self.message_box = page.locator("#oxd-toaster_1")
        self.edit_message_box = page.locator("(//div[contains(@class,'oxd-toast')])[2]")
        self.delete_message_box = page.locator("(//div[contains(@class,'oxd-toast')])[3]")
        self.edit_punch_in_field = page.locator("(//textarea[@placeholder='Type here'])[1]")
        self.save_button= page.locator("//button[normalize-space()='Save']")
        self.confirm_delete_button = page.locator("//button[normalize-space()='Yes, Delete']")

        # ----------------------------
        # Timesheet locators
        # ----------------------------
        self.add_timesheet_button = page.locator("input#btnAddTimesheet")
        self.employee_field = page.locator("input#employee")
        self.from_date_field = page.locator("input#fromDate")
        self.to_date_field = page.locator("input#toDate")
        self.save_timesheet_button = page.locator("input#btnSave")

        self.my_records_table = page.locator("//span[contains(normalize-space(), 'Record Found') or contains(normalize-space(), 'Records Found')]")

        # ----------------------------
        # Reports locators
        # ----------------------------
        self.view_report_button = page.locator("input#viewBtn")

    # ----------------------------
    # Navigation methods
    # ----------------------------
    def navigate_to_attendance(self):
        self.time_module.click()
        self.attendance_menu.click()

    def navigate_to_punchInOrOut(self):
        self.navigate_to_attendance()
        self.punch_sub_menu.click()

    def navigate_to_myrecords(self):
        self.navigate_to_attendance()
        self.my_records_sub_menu.click()

    def navigate_to_timesheets(self):
        self.time_module.click()
        self.timesheets_menu.click()

    def navigate_to_reports(self):
        self.time_module.click()
        self.reports_menu.click()

    # ----------------------------
    # Attendance actions
    # ----------------------------
    def punch_in(self, description: str, time: str):
        self.navigate_to_punchInOrOut()
        self.description_field.fill(description)
        self.time_field.fill(time)
        self.punch_in_button.click()

    def punch_out(self, description: str, time: str):
        self.navigate_to_punchInOrOut()
        self.description_field.fill(description)
        self.time_field.fill(time)
        self.punch_out_button.click()

    def get_message(self) -> str:
        return self.message_box.text_content()
    
    def get_edit_message(self) -> str:
        """
        Wait for and return the text of the 'Successfully Updated' toast after editing a punch.
        """
        self.edit_message_box.wait_for(timeout=5000)  # wait up to 5 seconds
        return self.edit_message_box.text_content()
    
    def get_delete_message(self) -> str:
        self.delete_message_box.wait_for(timeout=5000)
        return self.delete_message_box.text_content()

    
    def update_punch(self, description: str, new_description: str, new_time: str):
        self.navigate_to_myrecords()

        # Wait for the table to load
        self.my_records_table.wait_for(state="visible")

        time.sleep(5)

        # Directly find the edit icon in the row with the description
        xpath = f"//span[normalize-space()='{description}']/ancestor::div[contains(@class,'oxd-table-row')]//i[contains(@class,'bi-pencil-fill')]"
        print(f"Trying to click on element with XPath: {xpath}")


        edit_button = self.page.locator(
            f"//span[normalize-space()='{description}']/ancestor::div[contains(@class,'oxd-table-row')]//i[contains(@class,'bi-pencil-fill')]"
        )


        time.sleep(5)
        edit_button.wait_for(state="visible")
        time.sleep(5)
        edit_button.click()


        time.sleep(5)


        self.edit_punch_in_field.wait_for(state="visible")
        self.edit_punch_in_field.click()
        time.sleep(5)
        self.edit_punch_in_field.fill(new_description)
        time.sleep(5)
        self.save_button.click()


    def delete_punch(self, description: str):

        self.navigate_to_myrecords()

        # Wait for the table to load
        self.my_records_table.wait_for(state="visible")
        time.sleep(3)

        # Construct XPath for the delete icon in the row with the description
        delete_button = self.page.locator(f"//span[normalize-space()='{description}']/ancestor::div[contains(@class,'oxd-table-row')]//i[contains(@class,'bi-trash')]")
        print(f"Trying to click on delete element with XPath: {delete_button}")

        time.sleep(5)
        delete_button.wait_for(state="visible")
        time.sleep(5)
        delete_button.click()


        # Wait for the confirmation dialog to appear
        self.confirm_delete_button.wait_for(state="visible")
        time.sleep(2)
        self.confirm_delete_button.click()





    # ----------------------------
    # Timesheet actions
    # ----------------------------
    def add_timesheet(self, employee, from_date, to_date):
        self.navigate_to_timesheets()
        self.add_timesheet_button.click()
        self.employee_field.fill(employee)
        self.from_date_field.fill(from_date)
        self.to_date_field.fill(to_date)
        self.save_timesheet_button.click()

    # ----------------------------
    # Reports actions
    # ----------------------------
    def view_report(self, employee, from_date, to_date):
        self.navigate_to_reports()
        self.employee_field.fill(employee)
        self.from_date_field.fill(from_date)
        self.to_date_field.fill(to_date)
        self.view_report_button.click()
