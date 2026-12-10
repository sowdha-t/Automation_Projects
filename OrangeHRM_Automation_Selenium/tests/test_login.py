import pytest

from pages.login_page import LoginPage


@pytest.mark.smoke
def test_home_url_accessibility(driver):
    assert driver.title == "OrangeHRM"
    assert "orangehrmlive.com" in driver.current_url


@pytest.mark.smoke
def test_login_fields_visibility(driver):
    login_page = LoginPage(driver)
    assert login_page.is_username_field_visible(), \
        "Username field is not visible"
    assert login_page.is_username_field_enabled(), \
        "Username field is not enabled"
    assert login_page.is_password_field_visible(), \
        " Password field is not visible"
    assert login_page.is_password_field_enabled(), \
        "Password field is not enabled"