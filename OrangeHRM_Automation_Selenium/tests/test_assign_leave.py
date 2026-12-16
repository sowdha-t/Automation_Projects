import pytest

from pages.assign_leave_page import AssignLeavePage
from pages.dashboard_page import DashboardPage
from pages.leave_entitlements_page import LeaveEntitlementsPage
from pages.leave_list_page import LeaveListPage
from utils.json_reader import JsonReader
from pathlib import Path

data_file_path = Path(__file__).resolve().parent.parent / "test-data" / "employee-data.json"
file_data = JsonReader.read_json(data_file_path)
leave_details_record_data = file_data["leave_record_details"]

@pytest.mark.wip
@pytest.mark.parametrize("leave_details_data",[leave_details_record_data],ids=["Assign leave to valid employee"])
def test_assign_leave_e2e_flow_TC_09(logged_in_user,leave_details_data):
    #preconditions for this test
    #valid employee and he should have leave balance
    # and date should be in the condition allowed in leave entitlement
    user_name = leave_details_data["username"]
    #Go to leave page
    dashboard_page = DashboardPage(logged_in_user)
    dashboard_page.click_menu_item("Leave")

    dashboard_page.verify_navigation_url("/leave/viewLeaveList")
    #add the leave entitlement to the user

    leave_entitlements_page = LeaveEntitlementsPage(logged_in_user)
    entitlement_details = leave_entitlements_page.add_leave_entitlement(leave_details_data)
    print(entitlement_details)

    #Now assign leave
    assign_leave_page = AssignLeavePage(logged_in_user)
    assigned_leave_details = assign_leave_page.assign_leave(leave_details_data)
    print("Assigned Leave Details:",assigned_leave_details)
    assert assigned_leave_details["success_toast_message"] == "Successfully Saved", (
        f"Leave assignment failed. "
        f"Expected: Successfully Saved, "
        f"Actual: {assigned_leave_details['success_toast_message']}"
    )
    assigned_leave_type = assigned_leave_details["leave_type"]
    assigned_leave_date = assigned_leave_details["leave_date"]
    assigned_leave_status = assigned_leave_details["leave_status"]

    #verify the record in leave list page
    leave_list_page = LeaveListPage(logged_in_user)
    leave_list_record = leave_list_page.verify_leave_record_exists(assigned_leave_details)
    print(f"Leave list record found: {leave_list_record}")
    assert leave_list_record, "No leave record found for the employee"
    assert len(leave_list_record) > 0

    matching_records = [
        record for record in leave_list_record
        if (
                record["leave_type"] == assigned_leave_type
                and record["leave_date"] == assigned_leave_date
                and record["leave_status"].split(" (")[0] == assigned_leave_status
                and " ".join(record["username"].split())== " ".join(user_name.split())
        )
    ]
    print("Matching records:",matching_records)
    assert matching_records, "Expected leave record was not found"

    actual_record = matching_records[0]

    assert " ".join(actual_record["username"].split()) == " ".join(user_name.split())

    assert actual_record["leave_date"] == assigned_leave_date

    assert actual_record["leave_type"] == assigned_leave_type

    assert float(actual_record["leave_taken"]) == 1.0

    actual_status = actual_record["leave_status"].split(" (")[0]
    assert actual_status == assigned_leave_status

    assert actual_record["leave_comment"] == leave_details_data["leave_comments"]