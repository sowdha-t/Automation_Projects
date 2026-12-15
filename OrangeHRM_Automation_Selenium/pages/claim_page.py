from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pathlib import Path

from pages.base_page import BasePage
from selenium.webdriver.common.by import By


class ClaimPage(BasePage):
    def __init__(self,driver):
        super().__init__(driver)
        #locators
        self._submit_claim_tab = (By.LINK_TEXT,"Submit Claim")
        self._claim_event_field_dropdown = (By.XPATH,
            "//label[text()='Event']/parent::div//following-sibling::div//div[contains(@class,'oxd-select-text-input')]")
        self._currency_field_dropdown = (By.XPATH,
            "//label[text()='Currency']/parent::div//following-sibling::div//div[contains(@class,'oxd-select-text-input')]")

        self._remarks_field = (By.TAG_NAME,"textarea")
        self._create_claim_button = (By.XPATH,"//button[normalize-space()='Create']")
        self._success_toast_message = (By.CSS_SELECTOR, ".oxd-toast-content--success .oxd-text--toast-message")

        #claim request detail
        self._claim_reference_id = (By.XPATH, "//label[normalize-space()='Reference Id']/parent::div//following-sibling::div/input")
        self._claim_event =(By.XPATH,"//label[normalize-space()='Event']/parent::div//following-sibling::div/input")
        self._claim_status = (By.XPATH,"//label[normalize-space()='Status']/parent::div//following-sibling::div/input")
        self._claim_currency = (By.XPATH,"//label[normalize-space()='Currency']/parent::div//following-sibling::div/input")
        self._claim_remarks = (By.XPATH, "//label[normalize-space()='Remarks']/parent::div//following-sibling::div/textarea")

        #Add expenses locator
        self._expense_record_header = (By.XPATH,
                                       "//h6[text()='Expenses']/parent::div/parent::div/following-sibling::div[1]//span")
        self._add_expenses_button = (By.XPATH,"//h6[text()='Expenses']/following-sibling::button[normalize-space()='Add']")
        self._expense_type_field_dropdown = (By.XPATH,"//label[normalize-space()='Expense Type']/parent::div/following-sibling::div//div[contains(@class,'oxd-select-text-input')]")
        self._expense_amount_field = (By.XPATH,"//label[normalize-space()='Amount']/parent::div//following-sibling::div/input")
        self._expense_date_field = (By.CSS_SELECTOR,"input[placeholder='yyyy-dd-mm']")
        self._expense_notes_field = (By.XPATH,"//label[text()='Note']/parent::div/following-sibling::div/textarea")
        self._expense_save_button = (By.XPATH,"//button[normalize-space()='Save']")
        self._expense_records = (By.XPATH, "(//div[@class='oxd-table-body'])[1]")
        self._expense_row_cells = (By.XPATH, "//div[@role='cell']")

        #attachment fields

        self._attachments_record_header  = (By.XPATH, "//h6[text()='Attachments']/parent::div/parent::div/following-sibling::div[1]//span[contains(normalize-space(),'Record')]")
        self._add_attachment_button = (By.XPATH, "//h6[text()='Attachments']/following-sibling::button[normalize-space()='Add']")
        self._attachment_select_file_field = (By.CSS_SELECTOR,"input[type='file']")
        self._attachment_comment_field = (By.CSS_SELECTOR,"textarea[placeholder='Type comment here']")
        self._attachment_save_button = (By.XPATH,"//button[normalize-space()='Save']")
        self._attachment_records= (By.XPATH, "(//div[@class='oxd-table-body'])[1]")
        self._attachment_row_cells = (By.XPATH, "//div[@role='cell']")

        #Submit claim button
        self._submit_claim_button  =(By.XPATH, "//button[normalize-space()='Submit']")

        self._loading_spinner = (By.CSS_SELECTOR,"div.oxd-loading-spinner")




    def get_expense_records(self):
        all_expense_records = self.get_list_of_elements(self._expense_records)
        print(f"Expense records length:{len(all_expense_records)}")
        submitted_expense_details = []
        if len(all_expense_records) > 0:
            '''for record in all_expense_records:
                cells = record.find_elements(self._expense_row_cells)
                submitted_expense_details.append({
                    "expense_type" : cells[2].text,
                    "expense_amount" : cells[5].text,
                    "expense_date" : cells[3].text,
                    "expense_notes" : cells[4].text,
                })'''
        return submitted_expense_details


    def select_currency_dropdown(self,claim_currency_type):
        xpath_for_currency_type = f"//div[@role='option']/span[normalize-space()='{claim_currency_type}']"
        self.click(self._currency_field_dropdown)
        currency_type_locator = (By.XPATH, xpath_for_currency_type)
        self.click(currency_type_locator)

    def select_claim_event_field_dropdown(self,event):
        xpath_for_claim_event = f"//div[@role='option']/span[normalize-space()='{event}']"
        self.click(self._claim_event_field_dropdown)
        claim_event_locator = (By.XPATH, xpath_for_claim_event)
        self.click(claim_event_locator)

    def select_claim_expense_type_dropdown(self,expense_type):
        xpath_for_expense_type = f"//div[@role='option']/span[normalize-space()='{expense_type}']"
        self.click(self._expense_type_field_dropdown)
        expense_type_locator = (By.XPATH, xpath_for_expense_type)
        self.click(expense_type_locator)

    def click_submit_claim_tab(self):
        self.click(self._submit_claim_tab)

    def create_claim_request(self,emp_claim_details):
        claim_event = emp_claim_details["claim_event"]
        claim_currency_type = emp_claim_details["claim_currency"]
        claim_remarks = emp_claim_details["claim_remarks"]

        submitted_claim_request_details = {}
        self.select_claim_event_field_dropdown(claim_event)
        self.select_currency_dropdown(claim_currency_type)
        self.type_text(self._remarks_field,claim_remarks)
        self.click(self._create_claim_button)
        toast_message = self.get_toast_message()

        #getting claim request details
        self.wait_for_url_contains("/claim/submitClaim/id")
        reference_id = self.get_claim_reference_id()
        claim_event = self.get_input_value(self._claim_event)
        claim_status = self.get_input_value(self._claim_status)
        claim_currency = self.get_input_value(self._claim_currency)
        claim_remarks = self.get_input_value(self._claim_remarks)
        submitted_claim_request_details["reference_id"] = reference_id
        submitted_claim_request_details["claim_event"] = claim_event
        submitted_claim_request_details["claim_status"] = claim_status
        submitted_claim_request_details["claim_currency"] = claim_currency
        submitted_claim_request_details["claim_remarks"] = claim_remarks
        submitted_claim_request_details["toast_message"] = toast_message

        print(f"submitted claim request details:{submitted_claim_request_details}")

        return submitted_claim_request_details


    def get_toast_message(self):
        wait = WebDriverWait(self.driver, 5, poll_frequency=0.1)
        toast_message = wait.until(EC.visibility_of_element_located(self._success_toast_message))
        print(toast_message.text)
        return toast_message.text

    def get_claim_reference_id(self):
        wait = WebDriverWait(self.driver, 15, poll_frequency=0.2)

        wait.until(
            lambda driver : self.find_visible(self._claim_reference_id).get_attribute("value").strip() != ""
        )

        return self.get_input_value(self._claim_reference_id)

    def add_expenses(self,emp_claim_details):
        # Add Expenses for the claim request
        claim_expense_type = emp_claim_details["claim_expense_type"]
        claim_expense_amount = emp_claim_details["claim_expense_amount"]
        claim_expense_date = emp_claim_details["claim_expense_date"]
        claim_expense_description = emp_claim_details["claim_expense_description"]
        submitted_expense_details = []
        #getting the expense record header
        old_expense_record_count_header_text = self.get_text(self._expense_record_header)
        print("Before expense dialog open:",old_expense_record_count_header_text)

        self.click(self._add_expenses_button)
        self.select_claim_expense_type_dropdown(claim_expense_type)
        self.type_text(self._expense_date_field,claim_expense_date)
        self.type_text(self._expense_amount_field,claim_expense_amount)
        self.type_text(self._expense_notes_field,claim_expense_description)

        self.click(self._expense_save_button)
        toast_message = self.get_toast_message()
        print(f"After saving expense details:{toast_message}")

        # getting expense details records
        self.wait_for_url_contains("/claim/submitClaim/id")
        self.wait_for_spinner_to_disappear()
        self.wait_for_expense_records_to_load(old_expense_record_count_header_text)
        new_expense_record_count_header_text = self.get_text(self._expense_record_header)
        print(f"Expense Record Count:{new_expense_record_count_header_text}")



    def wait_for_expense_records_to_load(self,old_record_text):
        wait = WebDriverWait(self.driver, 10, poll_frequency=0.1)
        wait.until(
            lambda driver : self.get_text(self._expense_record_header) != old_record_text
        )

    def wait_for_attachment_record_to_load(self,old_attachment_header_text):
        wait = WebDriverWait(self.driver, 5, poll_frequency=0.1)
        wait.until(
            lambda driver : self.get_text(self._attachments_record_header) != old_attachment_header_text
        )

    def add_attachments(self,emp_claim_details):
        claim_attachment_receipt_bill_comment = emp_claim_details["claim_attachment_receipt_bill_comment"]
        claim_attachment_receipt_bill_file = emp_claim_details["claim_attachment_receipt_bill_file"]

        old_attachment_header = self.get_text(self._attachments_record_header)
        print("Before attachment dialog open:",old_attachment_header)
        attachment_bill_file_path = str(Path(claim_attachment_receipt_bill_file).resolve())
        print(f"Attachment bill file path:{attachment_bill_file_path}")

        self.click(self._add_attachment_button)
        self.find_visible(self._attachment_comment_field)
        self.type_text(self._attachment_comment_field, claim_attachment_receipt_bill_comment)
        attachment_file_input = self.driver.find_element(*self._attachment_select_file_field)
        attachment_file_input.send_keys(attachment_bill_file_path)

        self.click(self._attachment_save_button)

        toast_message = self.get_toast_message()
        print(toast_message)
        self.wait_for_url_contains("/claim/submitClaim/id")
        self.wait_for_spinner_to_disappear()
        self.wait_for_attachment_record_to_load(old_attachment_header)
        print(self.get_text(self._attachments_record_header))

    def submit_claim_request(self):
        old_claim_status = self.get_input_value(self._claim_status)
        print("Before submitting claim request-Claim Status",old_claim_status)
        self.click(self._submit_claim_button)
        toast_message = self.get_toast_message()
        print(f"After submitting claim request",toast_message)
        self.wait_for_url_contains("/claim/submitClaim/id")
        self.wait_for_spinner_to_disappear()
        self.wait_for_submitted_claim_status(old_claim_status)

        claim_status = self.get_input_value(self._claim_status)
        print(f"after waiting:{claim_status}")

        return claim_status

    def wait_for_submitted_claim_status(self,old_claim_status):
        wait = WebDriverWait(self.driver, 5, poll_frequency=0.1)
        wait.until(
            lambda x : self.get_input_value(self._claim_status) == "Submitted"
        )

    def wait_for_spinner_to_disappear(self):
        wait = WebDriverWait(self.driver, 10, poll_frequency=0.1)
        wait.until(EC.invisibility_of_element_located(self._loading_spinner))





