from pages.dashboard_page import DashboardPage
import pytest
from pathlib import Path
from utils.json_reader import JsonReader

menu_item_data_file_path = Path(__file__).resolve().parent.parent / "test-data" / "menu-item-data.json"
menu_item_data = JsonReader.read_json(menu_item_data_file_path)
admin_user_menu_list = menu_item_data["admin_menu_items"]

@pytest.mark.wip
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

