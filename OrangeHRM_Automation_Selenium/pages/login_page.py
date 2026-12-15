from pages.base_page import BasePage
from selenium.webdriver.common.by import By
class LoginPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        #locators
        self._username_field = (By.NAME, "username")
        self._password_field = (By.NAME, "password")
        self._login_button = (By.CSS_SELECTOR, "button[type='submit']")
        self._login_error_message = (By.CSS_SELECTOR, "p.oxd-alert-content-text")

    def is_username_field_visible(self):
        return self.find_visible(self._username_field).is_displayed()

    def is_username_field_enabled(self):
        return self.find_visible(self._username_field).is_enabled()

    def is_password_field_visible(self):
        return self.find_visible(self._password_field).is_displayed()

    def is_password_field_enabled(self):
        return self.find_visible(self._password_field).is_enabled()

    def login(self,username,password):
        self.type_text(self._username_field,username)
        self.type_text(self._password_field,password)
        self.click(self._login_button)

    def get_error_message(self):
        return self.find_visible(self._login_error_message).text





