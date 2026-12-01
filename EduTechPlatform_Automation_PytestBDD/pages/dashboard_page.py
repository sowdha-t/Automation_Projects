from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class DashboardPage(BasePage):
    def __init__(self,driver):
       super().__init__(driver)
       self._menu_items_in_page = (By.CSS_SELECTOR, '#solutions p')
       self.__profile_sign_out = (By.XPATH, "(//p[normalize-space()='Sign Out'])[1]")
       self.__profile_image = (By.XPATH, "(//img[@alt='Profile'])[1]")
       self.__login_button = (By.XPATH, "(//button[@id='login-btn' and text()='Login'])[1]")
       self.__signup_button = (By.XPATH, "(//button[normalize-space()='Sign up'])[1]")
       self.__chat_widget = (By.CSS_SELECTOR,"span[aria-label='Chat Widget']")

    def verify_menu_items(self,expected_menu_items):
        menu_list_from_page = self.get_visible_menu_items_text()
        menu_assertion_list = {}
        print(f"Menu Items got from page{menu_list_from_page}")
        for item in expected_menu_items:
            if item in menu_list_from_page:
                print(f"Menu Item {item} is visible")
                menu_assertion_list[item] = True
            else:
                menu_assertion_list[item] = False

        return menu_assertion_list

    def get_visible_menu_items_text(self):
        menu_list_elements_from_page = self.wait_for_visiblity_of_all_elements(self._menu_items_in_page)
        menu_list_from_page = [element.text.strip() for element in menu_list_elements_from_page if
                               element.is_displayed()]
        return menu_list_from_page

    def click_sign_out_button(self):
        self.click_element(self.__profile_image)
        sign_out_button = self.find_presence_of_element(self.__profile_sign_out)
        # Trigger native DOM click (caught by Qwik's on:click handler) for handling flaky test
        self.driver.execute_script("arguments[0].click();", sign_out_button)


    def check_login_displayed(self):
        return self.find_visible(self.__login_button)

    def check_signup_displayed(self):
        return self.find_visible(self.__signup_button)

    def verify_dobby_guvi_assistant(self):
        self.find_visible(self.__chat_widget).is_displayed()
        self.click_element(self.__chat_widget)




