from pages.base_page import BasePage
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class AssignLeavePage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        #locators
        self._assign_leave_tab = (By.LINK_TEXT,"Assign Leave")
        self._more_tab = (By.XPATH, "//span[normalize-space()='More']")
        self._employee_name_field = (By.CSS_SELECTOR,"input[placeholder='Type for hints...']")
        self._searching_locator = (By.XPATH, "//div[@role='option' and normalize-space()='Searching....']")
        self._leave_type_dropdown = (By.XPATH, "//label[text()='Leave Type']/parent::div//following-sibling::div")
        self._leave_type_listbox = (
            By.CSS_SELECTOR,
            "div[role='listbox'].oxd-select-dropdown"
        )
        self._leave_balance_field = (By.CSS_SELECTOR,"p.orangehrm-leave-balance-text")
        self._from_date_field = (By.XPATH,"//label[text()='From Date']/parent::div//following-sibling::div//input")
        self._to_date_field = (By.XPATH,"//label[text()='To Date']/parent::div//following-sibling::div//input")
        self._comments_field = (By.TAG_NAME,"textarea")
        self._assign_button = (By.XPATH,"//button[contains(normalize-space(),'Assign')]")
        self._success_toast_message = (By.CSS_SELECTOR, ".oxd-toast-content--success .oxd-text--toast-message")

    def click_assign_leave_tab(self):
        assign_leave = self.driver.find_elements(
            *self._assign_leave_tab
        )
        if not any(element.is_displayed() for element in assign_leave):
            self.click(self._more_tab)

        self.click(self._assign_leave_tab)


    def assign_leave(self,leave_details_record):
        self.click_assign_leave_tab()
        assigned_leave_details = {}
        username = leave_details_record["username"]
        leave_type = leave_details_record["leave_type"]
        leave_comments = leave_details_record["leave_comments"]
        from_date = leave_details_record["leave_date"]
        initial_leave_balance_text = self.get_text(self._leave_balance_field)
        print(f"Leave balance while page loading: {initial_leave_balance_text}")

        self.select_emp_name_from_autocomplete_dropdown(username)
        self.select_leave_type(leave_type)
        self.type_text(self._from_date_field,from_date)

        #updated Leave balance text
        updated_leave_balance_text = self.get_leave_balance(initial_leave_balance_text)
        extract_leave_balance = updated_leave_balance_text.split(" ")
        print(f"After some time:{updated_leave_balance_text}")
        print(extract_leave_balance,extract_leave_balance[0])

        self.type_text(self._comments_field,leave_comments)

        date_field = self.find_visible(self._from_date_field)

        print("Requested date:", from_date)
        print("Actual From Date field value:", date_field.get_attribute("value"))
        to_date_field = self.find_visible(self._to_date_field)
        print("Actual To Date field value:", to_date_field.get_attribute("value"))

        self.click(self._assign_button)
        toast_message = self.get_success_toast_message()
        print(toast_message)

        assigned_leave_details = {
            "leave_date": from_date,
            "username": username,
            "leave_type": leave_type,
            "leave_balance": extract_leave_balance[0],
            "leave_taken": "1",
            "leave_status": "Scheduled",
            "leave_comment": leave_comments,
            "success_toast_message": toast_message
        }

        return assigned_leave_details



    def get_leave_balance(self,leave_balance_text):
        self.wait.until(lambda d : self.get_text(self._leave_balance_field) !=leave_balance_text)
        return self.get_text(self._leave_balance_field)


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
        #self.driver.execute_Script("argument[0].parentElement.scrollIntoView(block: 'nearest');",option)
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

    def get_success_toast_message(self):
        wait = WebDriverWait(
            self.driver,
            timeout=5,
            poll_frequency=0.1
        )
        toast_message = wait.until(
            EC.visibility_of_element_located(
                self._success_toast_message
            )
        )
        print(toast_message.text)
        return toast_message.text

