from selenium.common import TimeoutException
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC


class DashboardPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        # locators
        # Menu bar list
        self._menu_bar_items = (By.CSS_SELECTOR, ".oxd-main-menu span")

    def get_menu_item_list(self):
        menu_item_elements = self.get_list_of_elements(self._menu_bar_items)
        menu_item_list = []
        for element in menu_item_elements:
            menu_item_list.append(element.text)
        return menu_item_list

    def get_menu_item_locator(self, menu_name):
        xpath_for_locator = f"//a[contains(@class,'oxd-main-menu-item')][.//span[normalize-space()='{menu_name}']]"
        print(xpath_for_locator)
        return (By.XPATH, xpath_for_locator)

    def verify_menu_items_visibility_clickability(self,expected_menu_item_list):
        menu_items_status = {}
        for menu_name in expected_menu_item_list:
            locator = self.get_menu_item_locator(menu_name)

            #check visibility
            try:
                self.wait.until(EC.visibility_of_element_located(locator))
                is_visible = True
            except TimeoutException:
                is_visible = False

            #check clickability
            try:
                self.wait.until(EC.element_to_be_clickable(locator))
                is_clickable = True
            except TimeoutException:
                is_clickable = False

            menu_items_status[menu_name] = {
                "is_visible": is_visible,
                "is_clickable": is_clickable
            }

        return menu_items_status