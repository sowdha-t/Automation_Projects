import pytest
import os
from dotenv import load_dotenv
from pathlib import Path

from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage
from utils.excel_reader import ExcelReader

load_dotenv()
excel_file_path  = Path(__file__).resolve().parent.parent / "test-data" / "login-credentials.xlsx"
sheet_name = "login_data"
login_test_data=ExcelReader.read_excel(excel_file_path,sheet_name)

@pytest.mark.smoke
def test_home_url_accessibility_TC_02(driver):
    assert driver.title == "OrangeHRM"
    assert "orangehrmlive.com" in driver.current_url


@pytest.mark.smoke
def test_login_fields_visibility_TC_03(driver):
    login_page = LoginPage(driver)
    assert login_page.is_username_field_visible(), \
        "Username field is not visible"
    assert login_page.is_username_field_enabled(), \
        "Username field is not enabled"
    assert login_page.is_password_field_visible(), \
        " Password field is not visible"
    assert login_page.is_password_field_enabled(), \
        "Password field is not enabled"

@pytest.mark.parametrize("login_data", login_test_data, ids=[data["Test Case"] for data in login_test_data])
def test_login_functionality_TC_01(driver, login_data,get_config):
    login_page = LoginPage(driver)
    username = login_data["Username"]
    password_value = login_data["Password"]

    if login_data["Expected Result"] == "success":
        password = os.getenv(password_value)
        if not password:
            pytest.fail(f"Password environment variable {password_value} is not configured")
    else:
        password = password_value

    if login_data["Expected Result"] == "success":
        login_page.login(username, password)
        dashboard_page = DashboardPage(driver)
        dashboard_url = get_config.get("urls", "dashboard_url")
        dashboard_page.verify_navigation_url(dashboard_url)
        profile_name = dashboard_page.get_profile_name_in_dashboard()
        print(f"profile_name: {profile_name}")
        dashboard_page.click_logout_link()
        dashboard_page.verify_navigation_url("/login")
        assert "login" in dashboard_page.driver.current_url
        print(f"Successfully logged Out")
    elif login_data["Expected Result"] == "failure":
        login_page.login(username, password)
        error_text = login_page.get_error_message()
        print(f"Login Failure-expected message:{login_data['Expected Message']}")
        assert error_text == login_data['Expected Message']