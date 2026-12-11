import pytest
from pathlib import Path

from pages.dashboard_page import DashboardPage
from utils.json_reader import JsonReader
from pages.my_info_page import MyInfoPage
#Getting My Info page menu item data from external data
my_info_menu_item_data_file_path = Path(__file__).resolve().parent.parent / "test-data" / "my-info-menu-items-data.json"

my_info_menu_item_data = JsonReader.read_json(my_info_menu_item_data_file_path)
my_info_sub_menu_items = my_info_menu_item_data["my_info_menu_navigation"]

@pytest.mark.parametrize("my_info_menu_items", [my_info_sub_menu_items])
def test_my_info_menu_items_navigation(logged_in_admin_user, my_info_menu_items,get_config):
    my_info_page = MyInfoPage(logged_in_admin_user)
    dashboard_page = DashboardPage(logged_in_admin_user)
    #click the MyInfo page
    my_info_url = get_config.get("urls", "admin_url")
    dashboard_page.click_menu_item("My Info")
    dashboard_page.verify_navigation_url("/pim/viewPersonalDetails")

    #checking each menu item and verifying its navigation
    for menu in my_info_menu_items:
        menu_name = menu["menu_name"]
        assert my_info_page.is_submenu_visible(menu_name), (
            f"{menu_name} submenu is not visible"
        )
        menu_expected_url = menu["expected_url"]
        menu_expected_header = menu["expected_header"]
        print(f"Testing:{menu_name}, Testing Expected URL:{menu_expected_url},Testing Expected Header: {menu_expected_header}")
        header_title, page_url = my_info_page.verify_my_info_sub_menu(menu_name,menu_expected_url)
        assert header_title == menu_expected_header,(
            f"Expected header: {menu_expected_header}, "
            f"Actual header: {header_title}"
        )
        assert menu_expected_url in page_url, (
            f"Expected URL to contain: {menu_expected_url}, "
            f"Actual URL: {page_url}"
        )


