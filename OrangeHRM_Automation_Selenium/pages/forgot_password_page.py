from pages.base_page import BasePage
from selenium.webdriver.common.by import By

class ForgotPasswordPage(BasePage):
    def __init__(self,driver):
        super().__init__(driver)
        #forgot password page locators
        self._password_link = (By.CSS_SELECTOR,"p.orangehrm-login-forgot-header")
        self._username_field = (By.CSS_SELECTOR,"input[placeholder='Username']")
        self._reset_password_button = (By.CSS_SELECTOR,"button[type='submit']")
        self._username_empty_field_msg = (By.CSS_SELECTOR,"span.oxd-input-field-error-message")
        self._password_reset_success_msg = "Reset Password link sent successfully"
        self._reset_password_header_text = (By.CSS_SELECTOR,"h6.orangehrm-forgot-password-title")

    def click_forgot_password_link(self):
        self.click(self._password_link)

    def reset_password(self,username):
        self.type_text(self._username_field,username)
        self.click(self._reset_password_button)
        header_text = self.get_text(self._reset_password_header_text)
        print(f"Reset Password link header title: {header_text}")
        if header_text == self._password_reset_success_msg:
            return True, self._password_reset_success_msg
        else:
            return False, header_text

