from pages.base_page import BasePage
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


class LeaveListPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        #locators
        #filling only the necessary fields
        self._leave_list_tab = (By.LINK_TEXT, "Leave List")
        self._more_tab = (By.XPATH, "//span[normalize-space()='More']")
        self._employee_name_field = (By.CSS_SELECTOR, "input[placeholder='Type for hints...']")
        self._searching_locator = (By.XPATH, "//div[@role='option' and normalize-space()='Searching....']")

        #self._from_date_field = (By.XPATH,"//label[text()='To Date']//parent::div/following-sibling::div//input")
        #self._to_date_field = (By.XPATH,"//label[text()='From Date']//parent::div/following-sibling::div//input")
        self._leave_status_field = (By.XPATH,"//label[normalize-space()='Show Leave with Status']/parent::div/following-sibling::div//div[contains(@class, 'oxd-select-text')]")
        self._leave_type_dropdown = (By.XPATH, "//label[text()='Leave Type']/parent::div/following-sibling::div//div[contains(@class, 'oxd-select-text')]")
        self._leave_type_listbox = (
            By.CSS_SELECTOR,
            "div[role='listbox'].oxd-select-dropdown"
        )
        self._all_leave_records = (By.XPATH,"//div[@class='oxd-table-card']")
        self._all_row_cells = (By.XPATH,".//div[@role='cell']")
        self._search_button = (By.XPATH, "//button[normalize-space()='Search']")
        self._leave_records_header_text = (By.XPATH, "//div[@class='orangehrm-header-container']//span")


    def click_leave_navigation_tab(self, locator):

        elements = self.driver.find_elements(*locator)

        # Check whether the requested tab is directly visible
        if not any(element.is_displayed() for element in elements):
            # Open More menu
            self.click(self._more_tab)

        # Click the requested tab
        self.click(locator)


    def select_leave_status(self,leave_status):
        self.click(self._leave_status_field)
        xpath_for_leave_status_type= f"//div[@role='option']/span[text()='{leave_status}']"
        print(f"leave_status:{leave_status},XPATH:{xpath_for_leave_status_type}")
        self.click((By.XPATH, xpath_for_leave_status_type))

    def select_leave_type(self,leave_type):
        self.click(self._leave_type_dropdown)
        xpath_for_leave_type= f"//div[@role='option']/span[text()='{leave_type}']"
        listbox = self.wait.until(
            EC.visibility_of_element_located(self._leave_type_listbox)
        )
        print(self.driver.execute_script("""
            const el = document.querySelector(
                'div[role="listbox"].oxd-select-dropdown'
            );

            return {
                scrollHeight: el.scrollHeight,
                clientHeight: el.clientHeight,
                scrollTop: el.scrollTop,
                overflowY: getComputedStyle(el).overflowY
            };
        """))
        option_locator = (By.XPATH, xpath_for_leave_type)
        option = self.wait.until(EC.presence_of_element_located(option_locator))
        #self.driver.execute_Script("argument[0].parentElement.scrollIntoView(block: 'nearest');", option)
        # Scroll the dropdown container to the option
        self.driver.execute_script("""
                const container = arguments[0];
                const option = arguments[1];

                container.scrollTop =
                    option.offsetTop - container.offsetTop;
            """, listbox, option)
        self.click(option_locator)


    def select_emp_name_from_autocomplete_dropdown(self,username):
        emp_name_input_locator = self._employee_name_field
        self.click(emp_name_input_locator)
        self.type_text(emp_name_input_locator,username)

        self.wait_for_invisible(self._searching_locator)
        xpath_for_target_locator = f"//div[@role='option']//span[contains(normalize-space(),'{username}')]"
        target_locator = (By.XPATH, xpath_for_target_locator)
        print(target_locator)
        self.find_visible(target_locator)
        self.click(target_locator)

    def get_user_leave_record_details(self, username, old_rows):
        if old_rows:
            self.wait.until(EC.staleness_of(old_rows[0]))

        all_leave_records = self.get_list_of_elements(self._all_leave_records)
        leave_details = []

        clean_username = " ".join(username.split())

        for leave_record in all_leave_records:
            cells = leave_record.find_elements(
                By.XPATH, ".//div[@role='cell']"
            )

            username_from_table = " ".join(cells[2].text.split())

            if username_from_table == clean_username:
                leave_details.append({
                    "leave_date": cells[1].text,
                    "username": cells[2].text,
                    "leave_type": cells[3].text,
                    "leave_balance": cells[4].text,
                    "leave_taken": cells[5].text,
                    "leave_status": cells[6].text,
                    "leave_comment": cells[7].text
                })

        return leave_details

    def verify_leave_record_exists(self,assigned_leave_details):
        assigned_leave_type = assigned_leave_details["leave_type"]
        #assigned_leave_date = assigned_leave_details["leave_date"]
        assigned_leave_status = assigned_leave_details["leave_status"]
        username = assigned_leave_details["username"]
        #click the Leave list tab
        self.click_leave_navigation_tab(self._leave_list_tab)

        self.select_leave_status(assigned_leave_status)
        self.select_leave_type(assigned_leave_type)
        self.select_emp_name_from_autocomplete_dropdown(username)
        if not self.get_text(self._leave_records_header_text) == "No Records Found":
            old_rows = self.get_list_of_elements(self._all_leave_records)
        else:
            old_rows = None
        self.click(self._search_button)

        leave_details = self.get_user_leave_record_details(username,old_rows)

        print(f"from leave records:{leave_details}")

        return leave_details


