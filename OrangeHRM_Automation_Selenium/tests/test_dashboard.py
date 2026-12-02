from pages.dashboard_page import DashboardPage
import pytest

@pytest.mark.wip
@pytest.mark.parametrize("menu_list",[["Admin","PIM","Leave","Time","Recruitment","My Info","Performance","Dashboard"]])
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

