import pytest
from pathlib import Path

from pages.claim_page import ClaimPage
from utils.json_reader import JsonReader
from pages.dashboard_page import DashboardPage


emp_data_filepath = Path(__file__).resolve().parent.parent / "test-data" / "employee-data.json"
valid_emp_data = JsonReader.read_json(emp_data_filepath)
valid_emp_details_for_claim = valid_emp_data["valid_emp_details_for_claim"]


@pytest.mark.wip
@pytest.mark.parametrize("emp_claim_details",[valid_emp_details_for_claim],ids=["Claim Request submission for valid employee"])
def test_claim_request_e2e_flow(driver,logged_in_employee_user,emp_claim_details):
    #preconditions for this Test- Valid employee user should logged in
    user_name = emp_claim_details["username"]
    # Go to leave page
    dashboard_page = DashboardPage(logged_in_employee_user)
    dashboard_page.verify_navigation_url("/dashboard/index")
    dashboard_page.click_menu_item("Claim")

    dashboard_page.verify_navigation_url("/claim/viewClaim")
    claim_page = ClaimPage(logged_in_employee_user)
    claim_page.click_submit_claim_tab()

    #Submitting claim request
    submitted_claim_request_details = claim_page.create_claim_request(emp_claim_details)
    assert submitted_claim_request_details["claim_status"] == "Initiated"
    assert submitted_claim_request_details["claim_event"] == emp_claim_details["claim_event"]
    assert submitted_claim_request_details["claim_currency"] == emp_claim_details["claim_currency"]
    assert submitted_claim_request_details["claim_remarks"] == emp_claim_details["claim_remarks"]

    reference_id = submitted_claim_request_details["reference_id"]

    submitted_expense_details = claim_page.add_expenses(emp_claim_details)


