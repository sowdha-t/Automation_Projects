import pytest
from pages.forgot_password_page import ForgotPasswordPage

@pytest.mark.smoke
@pytest.mark.xfail(
    reason="OrangeHRM demo application does not send the password reset link",
    strict=True
)
def test_forgot_password_TC_07(driver, valid_admin_credentials):
    valid_username = valid_admin_credentials[0]
    forget_password_page = ForgotPasswordPage(driver)
    forget_password_page.click_forgot_password_link()
    forget_password_page.wait_for_url_contains("/auth/requestPasswordResetCode")
    reset_status, header_text = forget_password_page.reset_password(valid_username)
    assert reset_status, f"Reset Password Failed - {header_text}"
