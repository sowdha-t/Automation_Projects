from selenium.webdriver.support.wait import WebDriverWait

from pages.base_page import BasePage
from selenium.webdriver.common.by import By

class ViewClaimPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        #Locators for View Claim page
        self._my_claim_tab = (By.LINK_TEXT, "My Claims")
        self._reference_id_field = (By.CSS_SELECTOR,"input[placeholder='Type for hints...']")
        self._search_button = (By.XPATH, "//button[normalize-space()='Search']")
        self._searching_locator = (By.XPATH, "//div[@role='option' and normalize-space()='Searching....']")

        self._claim_records = (By.XPATH, "//div[@class='oxd-table-card']")
        self._claim_row_cells = (By.XPATH, "//div[@role='cell']")

    def click_my_claim_tab(self):
        self.click(self._my_claim_tab)

    def select_reference_id_from_auto_dropdown(self,reference_id):
        ref_id_input_locator = self._reference_id_field
        self.click(ref_id_input_locator)
        self.type_text(ref_id_input_locator, reference_id)
        self.wait_for_invisible(self._searching_locator)
        xpath_for_target_locator = f"//div[@role='option']//span[contains(text(),'{reference_id}')]"
        target_locator = (By.XPATH, xpath_for_target_locator)
        self.find_visible(target_locator)
        self.click(target_locator)

    def search_claim_request(self,reference_id):
        self.select_reference_id_from_auto_dropdown(reference_id)
        self.click(self._search_button)
        claim_record_details = self.get_claim_records()
        return claim_record_details

    def get_claim_records(self):
        all_claim_records = self.get_list_of_elements(self._claim_records)
        print(f"Claim records count:{len(all_claim_records)}")
        self.wait_for_record_to_display()
        view_claim_record_details = []
        if len(all_claim_records) > 0:
            for record in all_claim_records:
                cells = record.find_elements(*self._claim_row_cells)
                view_claim_record_details.append({
                    "claim_event_ref_id": cells[0].text,
                    "claim_event_name" : cells[1].text,
                    "claim_event_description" : cells[2].text,
                    "claim_event_currency" : cells[3].text,
                    "claim_event_submitted_date" : cells[4].text,
                    "claim_event_status" : cells[5].text,
                    "claim_event_amount" : cells[6].text
                })
        return view_claim_record_details

    def wait_for_record_to_display(self):
        wait = WebDriverWait(self.driver, 10, poll_frequency=0.1)
        wait.until(
            lambda x : len(self.get_list_of_elements(self._claim_records)) == 1
        )
