from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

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
        self._add_expenses_button = (By.XPATH,"//h6[text()='Expenses']/following-sibling::button[normalize-space()='Add']")
        self._expense_type_field_dropdown = (By.XPATH,"//label[normalize-space()='Expense Type']/parent::div/following-sibling::div//div[contains(@class,'oxd-select-text-input')]")
        self._expense_amount_field = (By.XPATH,"//label[normalize-space()='Amount']/parent::div//following-sibling::div/input")
        self._expense_date_field = (By.CSS_SELECTOR,"input[placeholder='yyyy-dd-mm']")
        self._expense_notes_field = (By.XPATH,"//label[text()='Note']/parent::div/following-sibling::div/textarea")
        self._expense_save_button = (By.XPATH,"//button[normalize-space()='Save']")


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

        #Attachments for the claim request
        claim_attachment_receipt_bill = emp_claim_details["claim_attachment_receipt_bill"]
        claim_attachment_receipt_bill_comment = emp_claim_details["claim_attachment_receipt_bill_comment"]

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

        self.click(self._add_expenses_button)
        self.select_claim_expense_type_dropdown(claim_expense_type)
        self.type_text(self._expense_date_field,claim_expense_date)
        self.type_text(self._expense_amount_field,claim_expense_amount)
        self.type_text(self._expense_notes_field,claim_expense_description)

        self.click(self._expense_save_button)
        toast_message = self.get_toast_message()

        # getting expense details records
        self.wait_for_url_contains("/claim/submitClaim/id")


    def add_attachments(self,attachment_details):
        pass

    def submit_claim_request(self,submitted_claim_request_details):
        pass




