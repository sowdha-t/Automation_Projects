from utils.config_reader import ConfigReader
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

time_out = ConfigReader().get_int("settings", "timeout")
class BasePage:
    def __init__(self, driver, timeout=time_out):
        self.driver = driver
        self.timeout = timeout
        self.wait = WebDriverWait(self.driver, self.timeout)

    def find_visible(self,locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def type_text(self,locator,text):
        element = self.find_visible(locator)
        element.clear()
        element.send_keys(text)

    def click(self,locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()


    def get_list_of_elements(self,locator):
        return self.wait.until(EC.visibility_of_all_elements_located(locator))

    def wait_for_url_contains(self,expected_url):
        self.wait.until(EC.url_contains(expected_url))

    def get_text(self,locator):
        element = self.find_visible(locator)
        return element.text

    def wait_for_invisible(self,locator):
        self.wait.until(EC.invisibility_of_element(locator))

    def get_input_value(self, locator):
        element = self.find_visible(locator)
        return element.get_attribute("value")

    def verify_navigation_url(self, expected_url):
        self.wait.until(EC.url_contains(expected_url))



