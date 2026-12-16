import os
import pytest_html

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
def driver(get_config,request):
    browser = get_config.get("settings","browser")
    base_url = get_config.get("urls","base_url")
    headless = get_config.get_bool("settings","headless")
    if browser == "chrome":
        options = webdriver.ChromeOptions()
        options.page_load_strategy = "eager"
        options.add_argument("--disable-gpu")
        options.add_argument("--disable-extensions")
        if headless:
            options.add_argument("--headless=new")
            options.add_argument("--window-size=1920,1080")

        driver = webdriver.Chrome(options=options)
        driver.set_window_size(1920, 1080)

    elif browser == "firefox":
        options = webdriver.FirefoxOptions()
        if headless:
            options.add_argument("--headless")
            options.add_argument("--width=1920")
            options.add_argument("--height=1080")

        driver = webdriver.Firefox(options=options)
        driver.set_window_size(1920, 1080)

    elif browser == "edge":
        options = webdriver.EdgeOptions()
        options.add_argument("--disable-gpu")
        options.add_argument("--disable-extensions")

        if headless:
            options.add_argument("--headless-new")
            options.add_argument("--window-size=1920,1080")

        driver = webdriver.Edge(options=options)
        driver.set_window_size(1920, 1080)

    else:
        raise ValueError(f"Unsupported browser: {browser} Use chrome, firefox or edge")

    if not headless:
        driver.maximize_window()

    try:
        request.node.driver = driver
        driver.get(base_url)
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
def logged_in_user(driver,valid_admin_credentials):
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

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:

        # Retrieve the Selenium driver fixture
        driver = item.funcargs.get("driver")

        if driver:
            try:
                # Capture screenshot as Base64
                screenshot_base64 = driver.get_screenshot_as_base64()
                # Retrieve existing report extras
                extras = getattr(report, "extras", [])
                # Attach screenshot to HTML report
                extras.append(
                    pytest_html.extras.png(screenshot_base64)
                )

                report.extras = extras

            except Exception as e:
                print(f"screenshot capture failed: {e}")
                pass
