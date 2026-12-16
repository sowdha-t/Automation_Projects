from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage
from selenium.webdriver.common.by import By


class LeaveEntitlementsPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        #locators
        self._entitlement_tab = (By.XPATH, "//span[normalize-space()='Entitlements']")
        self._add_entitlement_menu_item = (By.LINK_TEXT, "Add Entitlements")
        self._employee_name_field = (By.CSS_SELECTOR,"input[placeholder='Type for hints...']")
        self._searching_locator = (By.XPATH,"//div[@role='option' and normalize-space()='Searching....']")
        self._leave_type_dropdown = (By.XPATH, "//label[text()='Leave Type']/parent::div//following-sibling::div")
        self._leave_type_listbox = (
            By.CSS_SELECTOR,
            "div[role='listbox'].oxd-select-dropdown"
        )
        self._leave_period_field = (By.XPATH,"//label[text()='Leave Period']/parent::div//following-sibling::div")
        self._entitlement_field = (By.XPATH,"//label[text()='Entitlement']/parent::div//following-sibling::div/input")
        self._search_button = (By.XPATH, "//button[normalize-space()='Save']")
        self._dialog_box = (By.CSS_SELECTOR, "[role='document']")
        self._confirm_button = (By.XPATH,"//button[normalize-space()='Confirm']")
        self._success_toast_message =(By.CSS_SELECTOR,".oxd-toast-content--success .oxd-text--toast-message")

    def click_entitlement_tab(self):
        self.click(self._entitlement_tab)

    def click_add_entitlement_menu_item(self):
        self.click(self._add_entitlement_menu_item)

    def click_search(self):
        self.click(self._search_button)

    def add_leave_entitlement(self,leave_details_data):
        username = leave_details_data["username"]
        leave_type = leave_details_data["leave_type"]
        entitlement_days = "10"
        self.click_entitlement_tab()
        self.click_add_entitlement_menu_item()
        self.select_emp_name_from_autocomplete_dropdown(username)
        self.select_leave_type(leave_type)
        leave_period = self.get_leave_period()
        self.type_text(self._entitlement_field,entitlement_days)
        self.click_search()
        self.find_visible(self._dialog_box)
        self.click(self._confirm_button)
        toast_message = self.get_success_toast_message()
        entitlement_details = {
            "leave_period": leave_period,
            "entitlement_days": entitlement_days,
            "leave_type": leave_type,
            "toast_message": toast_message
        }
        return entitlement_details

    def get_leave_period(self):
        leave_period = self.get_text(self._leave_period_field)
        return leave_period




    def select_leave_type(self,leave_type):
        self.click(self._leave_type_dropdown)
        xpath_for_leave_type= f"//div[@role='option']/span[text()='{leave_type}']"
        listbox = self.wait.until(
            EC.visibility_of_element_located(self._leave_type_listbox)
        )
        print(f"XPATH for leave type: {xpath_for_leave_type}")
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

