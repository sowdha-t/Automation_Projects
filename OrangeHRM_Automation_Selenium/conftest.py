import os

from pages.login_page import LoginPage
from utils.config_reader import ConfigReader
from selenium import webdriver
import pytest
from dotenv import load_dotenv
load_dotenv()

@pytest.fixture(scope="session")
def get_config():
    return ConfigReader()

@pytest.fixture(scope="function")
def driver(get_config):
    browser = get_config.get("settings","browser")
    base_url = get_config.get("urls","base_url")
    if browser == "chrome":
        driver = webdriver.Chrome()
    elif browser == "firefox":
        driver = webdriver.Firefox()
    else:
        raise ValueError(f"Unsupported browser: {browser}")

    try:
        driver.get(base_url)
        driver.maximize_window()
        yield driver
    finally:
        driver.quit()


@pytest.fixture(scope="session")
def valid_admin_credentials():
    valid_user = os.getenv("ADMIN_USER")
    valid_password = os.getenv("ADMIN_PASSWORD")
    if not valid_user or not valid_password:
        pytest.fail("Valid Credentials for admin are not provided in the env file")
    return valid_user, valid_password

@pytest.fixture(scope="session")
def valid_employee_credentials():
    valid_user = os.getenv("EMPLOYEE_USER")
    valid_password = os.getenv("EMPLOYEE_PASSWORD")
    if not valid_user or not valid_password:
        pytest.fail("Valid Credentials for employees are not provided in the env file")
    return valid_user, valid_password

@pytest.fixture(scope="session")
def new_emp_password():
    new_emp_password = os.getenv("NEW_EMP_PASSWORD")
    if not new_emp_password:
        pytest.fail("New Employee Password not provided in the env file")
    return new_emp_password

@pytest.fixture(scope="function")
def logged_in_admin_user(driver,valid_admin_credentials):
    username , password = valid_admin_credentials[0],valid_admin_credentials[1]
    print(f"Logging in as admin user: {username}")
    login_page = LoginPage(driver)
    login_page.login(username,password)
    return driver

@pytest.fixture(scope="function")
def logged_in_employee_user(driver,valid_employee_credentials):
    username , password = valid_employee_credentials[0],valid_employee_credentials[1]
    print(f"Logging in as employee user: {username}")
    login_page = LoginPage(driver)
    login_page.login(username, password)
    return driver
