from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from selenium.webdriver.common.by import By
from datetime import datetime


class AddEmployeePage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        #locators
        #add employee tab
        self._add_employee_tab = (By.LINK_TEXT, 'Add Employee')
        #Form fields
        self._first_name_field = (By.NAME, "firstName")
        self._last_name_field = (By.NAME, "lastName")
        self._middle_name_field = (By.NAME, "middleName")
        self._create_login_details_toggle_link = (By.XPATH,"//span[contains(@class,'oxd-switch-input')]/parent::label")
        self._create_login_details_checkbox = (
            By.CSS_SELECTOR,
            ".oxd-switch-wrapper input[type='checkbox']"
        )

        self._username_field = (By.XPATH, "//label[text()='Username']/ancestor::div[contains(@class,'oxd-input-group')]//input")
        self._password_field = (By.XPATH, "//label[text()='Password']/ancestor::div[contains(@class,'oxd-input-group')]//input[@type='password']")
        self._confirm_password_field = (By.XPATH, "//label[text()='Confirm Password']/ancestor::div[contains(@class,'oxd-input-group')]//input[@type='password']")

        self._save_button = (By.CSS_SELECTOR, "button[type='submit']")
        self._success_toast_message = (
            By.CSS_SELECTOR,
            ".oxd-toast-content--success .oxd-text--toast-message"
        )

    def get_success_toast_message(self):
        wait = WebDriverWait(
            self.driver,
            timeout=5,
            poll_frequency=0.1
        )
        toast_message = wait.until(
            EC.visibility_of_element_located(
                self._success_toast_message
            )
        )

        return toast_message.text

    def add_new_employee_details(self, new_emp_details):
        first_name = new_emp_details["first_name"]
        middle_name = new_emp_details["middle_name"]
        last_name = new_emp_details["last_name"]
        username = (
            f"{new_emp_details['username_prefix']}"
            f"{datetime.now():%Y%m%d%H%M%S}"
        )
        print(f"user name generated: {username}")
        password = new_emp_details['password']

        self.type_text(self._first_name_field, first_name)
        self.type_text(self._middle_name_field, middle_name)
        self.type_text(self._last_name_field, last_name)


        self.click(self._create_login_details_toggle_link)
        if self.is_create_login_details_enabled():
            self.type_text(self._username_field, username)
            self.type_text(self._password_field, password)
            self.type_text(self._confirm_password_field, password)

        saved_emp_details = {
            "username": username,
            "password": password,
            "first_name": first_name,
            "middle_name": middle_name,
            "last_name": last_name
        }

        self.click(self._save_button)
        print("Save button clicked")
        saved_emp_details["toast_message"] = self.get_success_toast_message()
        return saved_emp_details

    def click_add_employee_tab(self):
        self.click(self._add_employee_tab)

    def is_create_login_details_enabled(self):
        return self.driver.find_element(
            *self._create_login_details_checkbox
        ).is_selected()