from pages.dashboard_page import DashboardPage
import pytest
from pathlib import Path
from utils.json_reader import JsonReader

menu_item_data_file_path = Path(__file__).resolve().parent.parent / "test-data" / "menu-item-data.json"
menu_item_data = JsonReader.read_json(menu_item_data_file_path)
admin_user_menu_list = menu_item_data["admin_menu_items"]
admin_user_navigation_data = menu_item_data["admin_user_menu_navigation"]

@pytest.mark.parametrize("menu_list",[admin_user_menu_list],ids=["admin_user"])
def test_menu_items_verification(logged_in_user,menu_list):
    dashboard_page = DashboardPage(logged_in_user)
    expected_menu_list = menu_list
    print(f"expected_menu_list: {expected_menu_list}")
    menu_items_from_page = dashboard_page.get_menu_item_list()
    print(f"Menu items from page:{menu_items_from_page}")
    assert all(item in menu_items_from_page for item in expected_menu_list)

    menu_status = dashboard_page.verify_menu_items_visibility_clickability(expected_menu_list)
    print(f"Verify visibility clickability result: {menu_status}")
    for menu_name,status in menu_status.items():
        assert status["is_visible"], f"{menu_name} is not visible"
        assert status["is_clickable"], f"{menu_name} is not clickable"


@pytest.mark.parametrize("admin_user_navigation_data",admin_user_navigation_data,ids=lambda x:x["menu_name"])
def test_verify_menu_items_navigation(logged_in_user,admin_user_navigation_data):
    dashboard_page = DashboardPage(logged_in_user)
    print("menu name",admin_user_navigation_data["menu_name"])
    dashboard_page.click_menu_item(admin_user_navigation_data["menu_name"])
    dashboard_page.verify_navigation_url(admin_user_navigation_data["expected_url"])
    print("Dashboard page current url:",{dashboard_page.driver.current_url})
    assert admin_user_navigation_data["expected_url"] in dashboard_page.driver.current_url, \
        f"Expected url:{admin_user_navigation_data['expected_url']} is not in the navigation url"

    page_header_title = dashboard_page.get_page_header_title()
    print(f"page_header_title: {page_header_title}")
    assert page_header_title.strip() == admin_user_navigation_data["expected_header"], \
        f"Expected header title:{admin_user_navigation_data["expected_header"]} is not in the header of the page"

def verify_logged_in_user(logged_in_user):
    dashboard_page = DashboardPage(logged_in_user)
    dashboard_page.verify_navigation_url("/dashboard")
    assert "/dashboard" in dashboard_page.driver.current_url
    actual_profile_name = dashboard_page.get_profile_name_in_dashboard()
    print(f"profile_name: {actual_profile_name}")


@pytest.mark.smoke
def test_verify_logout_functionality(logged_in_user):
    dashboard_page = DashboardPage(logged_in_user)
    profile_name = dashboard_page.get_profile_name_in_dashboard()
    print(f"profile_name: {profile_name}")
    dashboard_page.click_logout_link()
    dashboard_page.verify_navigation_url("/login")
    assert "login" in dashboard_page.driver.current_url

