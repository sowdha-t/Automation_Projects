from pytest_bdd import given, when, then, scenarios, parsers

scenarios('../features/dashboard_page.feature')

@given('the user is logged in with the valid credentials from configuration')
def user_on_dashboard(login_page,valid_credentials,login_url):
    login_page.navigate_to_login_page(login_url)
    email_txt, password_txt = valid_credentials
    login_page.enter_login_details(email_txt, password_txt)
    login_page.submit_login_details()
    email_from_profile = login_page.get_profile_email_details()
    assert email_from_profile == valid_credentials[0]


@then('the following menu items should be visible')
def verify_menu_items(dashboard_page,datatable):
    expected_menu_item_list =[row[0].strip() for row in datatable[1:]]
    print(f"Expected menu items to be visible: {expected_menu_item_list}")
    menu_assertion_list = dashboard_page.verify_menu_items(expected_menu_item_list)
    print(menu_assertion_list)
    for key,value in menu_assertion_list.items():
        assert value, (f"{key} not found in menu items page")

@then('the Dobby Guvi Assistant should be displayed')
def verify_dobby_guvi_assistant(dashboard_page):
    dashboard_page.verify_dobby_guvi_assistant()

@when('the user clicks the Logout Option')
def click_logout_option(dashboard_page):
    dashboard_page.click_sign_out_button()

@then('the user should be logged out')
def verify_successful_logout(dashboard_page):
    assert dashboard_page.check_login_displayed()
    assert dashboard_page.check_signup_displayed()

@then('the user should be on the login page')
def verify_successful_logout(dashboard_page,home_page):
    print(f"after log out - url:{dashboard_page.get_current_url()}")
    assert "guvi.in" in dashboard_page.get_current_url()


