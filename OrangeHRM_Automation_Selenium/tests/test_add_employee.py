from pages.add_employee_page import AddEmployeePage
from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage
import pytest
from pathlib import Path
from utils.json_reader import JsonReader

emp_data_filepath = Path(__file__).resolve().parent.parent / "test-data" / "employee-data.json"
new_emp_data = JsonReader.read_json(emp_data_filepath)


@pytest.mark.parametrize("new_emp_details_test_data",[new_emp_data["new_employee"]],ids=["New Employee Creation"])
def test_create_employee_and_validate_login_TC_05(driver,valid_admin_credentials,new_emp_password,
                                            get_config,new_emp_details_test_data):
    username = valid_admin_credentials[0]
    password = valid_admin_credentials[1]
    login_page = LoginPage(driver)
    login_page.login(username, password)

    dashboard_page = DashboardPage(driver)
    dashboard_url = get_config.get("urls","dashboard_url")
    dashboard_page.verify_navigation_url(dashboard_url)
    pim_url = get_config.get("urls", "PIM_url")

    dashboard_page.click_menu_item("PIM")
    dashboard_page.verify_navigation_url(pim_url)

    add_employee_page = AddEmployeePage(driver)
    add_employee_page.click_add_employee_tab()
    #Getting the password details from .env file
    new_emp_details_test_data["password"] = new_emp_password

    new_emp = add_employee_page.add_new_employee_details(new_emp_details_test_data)
    print("New employee details added", new_emp)

    print(f"Toast message:{new_emp["toast_message"]}")

    assert new_emp["toast_message"] == new_emp_details_test_data["toast_message"], \
        f"User is not successfully created"

    #Logging out the admin and login the newly created user

    profile_name = dashboard_page.get_profile_name_in_dashboard()
    print(f"profile_name: {profile_name}")
    dashboard_page.click_logout_link()
    dashboard_page.verify_navigation_url("/login")
    assert "login" in dashboard_page.driver.current_url
    print(f"Successfully logged Out")
    #Logging the newly created employee
    print(f"New employee logging", new_emp["username"])
    new_emp_username = new_emp["username"]
    new_emp_password = new_emp["password"]
    login_page.login(new_emp_username,new_emp_password)

    print(dashboard_page.driver.current_url)
    print(dashboard_page.driver.title)
    dashboard_page.wait_for_url_contains("/dashboard")
    assert "/dashboard" in dashboard_page.driver.current_url

    expected_profile_name = f"{new_emp["first_name"]} {new_emp["last_name"]}"
    actual_profile_name = dashboard_page.get_profile_name_in_dashboard()

    assert actual_profile_name == expected_profile_name, f"Newly created user names are not matching"




