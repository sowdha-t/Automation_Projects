from pages.base_page import BasePage
from selenium.webdriver.common.by import By

class MyInfoPage(BasePage):
    def __init__(self,driver):
        super().__init__(driver)
        #locators
        self._my_info_menu_list = (By.CSS_SELECTOR,"div.orangehrm-tabs a")
        self._my_info_header_title = (By.XPATH,"(//h6[contains(@class,'orangehrm-main-title')])[1]")

    def get_submenu_locator(self,menu_name):
        return (By.LINK_TEXT, menu_name)

    def is_submenu_visible(self, menu_name):
        return self.find_visible(
            self.get_submenu_locator(menu_name)
        ).is_displayed()

    def verify_my_info_sub_menu(self, menu_name,expected_url):
        menu_locator = self.get_submenu_locator(menu_name)
        self.click(menu_locator)
        self.wait_for_url_contains(expected_url)
        header_title = self.get_text(self._my_info_header_title)
        page_url = self.driver.current_url
        return header_title,page_url

