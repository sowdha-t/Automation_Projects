import allure
import pytest
import os
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.edge.options import Options as EdgeOptions

from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage
from utils.config_reader import ConfigReader
from pages.home_page import HomePage

def pytest_addoption(parser):
    parser.addoption("--browser", action="store",
                     default=ConfigReader().get("settings", "browser"),
                     help="chrome | firefox | edge | safari")
    parser.addoption("--headless", action="store_true", default=False,
                     help="Run without opening a browser window")

@pytest.fixture(scope="function")
def driver(request):
    """Starts a browser before each test and always closes it afterwards."""
    browser = request.config.getoption("--browser").lower()
    headless = request.config.getoption("--headless")
    driver = None
    if browser == "chrome":
        options = ChromeOptions()
        options.page_load_strategy = "eager"
        options.add_argument("--disable-gpu")
        options.add_argument("--disable-extensions")
        if headless:
            options.add_argument("--headless=new")
            options.add_argument("--window-size=1920,1080")
        driver = webdriver.Chrome(options=options)

    elif browser == "firefox":
        options = FirefoxOptions()
        if headless:
            options.add_argument("--headless")
            options.add_argument("--width=1920")
            options.add_argument("--height=1080")
        driver = webdriver.Firefox(options=options)

    elif browser == "edge":
        options = EdgeOptions()
        options.add_argument("--disable-gpu")
        options.add_argument("--disable-extensions")
        if headless:
            options.add_argument("--headless=new")
            options.add_argument("--window-size=1920,1080")
        driver = webdriver.Edge(options=options)

    else:
        raise ValueError(f"Unsupported browser: {browser}. Use chrome or firefox or edge")

    if not headless:
        driver.maximize_window()
    request.node.driver = driver
    yield driver
    driver.quit()

@pytest.fixture(scope="session")
def config():
    return ConfigReader()

@pytest.fixture(scope="session")
def base_url(config):
    return config.get("urls","base_url")

@pytest.fixture(scope="session")
def login_url(config):
    return config.get("urls","login_url")

@pytest.fixture(scope="session")
def register_url(config):
    return config.get("urls","signup_url")

@pytest.fixture(scope="function")
def home_page(driver):
    return HomePage(driver)

@pytest.fixture(scope="function")
def login_page(driver):
    return LoginPage(driver)

load_dotenv() #read values from .env file

@pytest.fixture(scope="session")
def valid_credentials():
    valid_email = os.getenv("GUVI_EMAIL")
    valid_pswd = os.getenv("GUVI_PASSWORD")
    if not valid_email or not valid_pswd:
        pytest.fail("valid email and pswd credentials are missing in .env file")
    return valid_email,valid_pswd

@pytest.fixture(scope="function")
def dashboard_page(driver):
    return DashboardPage(driver)

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    #On failure attach the screenshot to allure report
    outcome = yield
    report = outcome.get_result()
    #setup is included because pytest-bdd runs Given steps as fixture
    if report.when in("setup", "call") and report.failed:
        driver = getattr(item, "driver",None)
        if driver:
            try:
                allure.attach(driver.get_screenshot_as_png(),
                              name="failure_screenshot", attachment_type=allure.attachment_type.PNG)
            except Exception:
                pass