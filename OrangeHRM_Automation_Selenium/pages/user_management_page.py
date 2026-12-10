from pages.base_page import BasePage
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


class UserManagementPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        #locators
        self._username_field = (By.XPATH, "//label[text()='Username']/ancestor::div[contains(@class,'oxd-input-group')]//input")
        self._search_btn = (By.XPATH, "//button[normalize-space()='Search']")
        #search records
        self._all_user_records = (By.CSS_SELECTOR,".oxd-table-body [role='row']")
        self._row_cells = (By.XPATH,".//div[@role='cell']")
        self._no_records_message = (By.XPATH,"//span[text()='No Records Found']")
        self._table_container = (By.CSS_SELECTOR,".orangehrm-container")

    def search_by_username(self, username):
        old_rows = self.get_list_of_elements(self._all_user_records)
        self.type_text(self._username_field,username)
        self.click(self._search_btn)
        if old_rows:
            self.wait.until(EC.staleness_of(old_rows[0]))

    def get_search_results(self):
        return self.get_list_of_elements(self._all_user_records)

    def get_search_record_user_details(self):
        all_user_records = self.get_search_results()
        user_details = []

        for record in all_user_records:
            cells= record.find_elements(*self._row_cells)
            user_details.append(
                {
                    "username":cells[1].text,
                    "emp_name":cells[3].text
                }

            )
        print(user_details)
        return user_details



