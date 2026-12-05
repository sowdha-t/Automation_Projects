import pytest

from pages.add_employee_page import AddEmployeePage
from pages.dashboard_page import DashboardPage
from pathlib import Path

from pages.user_management_page import UserManagementPage
from utils.json_reader import JsonReader

emp_data_filepath = Path(__file__).resolve().parent.parent / "test-data" / "new-employee-data.json"
new_emp_data = JsonReader.read_json(emp_data_filepath)

@pytest.mark.wip
@pytest.mark.parametrize("new_emp_details_test_data",[new_emp_data["new_employee"]])
def test_create_user_validate_in_user_management(logged_in_user,get_config,new_emp_details_test_data,new_emp_password):
    #create a new employee

    dashboard_page = DashboardPage(logged_in_user)
    pim_url = get_config.get("urls", "PIM_url")

    dashboard_page.click_menu_item("PIM")
    dashboard_page.verify_navigation_url(pim_url)
    
    add_employee_page = AddEmployeePage(logged_in_user)
    add_employee_page.click_add_employee_tab()
    # Getting the password details from .env file
    new_emp_details_test_data["password"] = new_emp_password

    new_emp = add_employee_page.add_new_employee_details(new_emp_details_test_data)
    print("New employee details added", new_emp)

    print(f"Toast message:{new_emp["toast_message"]}")

    assert new_emp["toast_message"] == new_emp_details_test_data["toast_message"], \
        f"User is not successfully created" 

    admin_url = get_config.get("urls", "admin_url")
    dashboard_page.click_menu_item("Admin")
    dashboard_page.verify_navigation_url(admin_url)

    #Verifying whether the created user record exists in Admin - User Management page
    user_management = UserManagementPage(logged_in_user)
    username = new_emp["username"]
    #username = "auto_user_20261204154458"
    user_management.search_by_username(username)

    search_result = user_management.get_search_record_user_details()

    assert len(search_result) == 1, \
        f"Expected exactly one record, but found {len(search_result)}"

    assert search_result[0]["username"] == new_emp["username"], (
            f"Expected username: {new_emp['username']}, "
            f"Actual username: {search_result[0]['username']}"
        )

    expected_employee_name = (
        f"{new_emp['first_name']} {new_emp['last_name']}"
        )

    assert search_result[0]["emp_name"] == expected_employee_name, (
        f"Expected employee name: {expected_employee_name}, "
        f"Actual employee name: {search_result[0]['emp_name']}"
        )




