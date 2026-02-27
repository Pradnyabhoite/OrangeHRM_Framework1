'''import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from utilities.config_reader import get_config_value
from utilities.logger import get_logger


@pytest.fixture(scope="function")
def setup():

    logger = get_logger()
    logger.info("Starting browser setup")

    browser = get_config_value("browser")
    url = get_config_value("base_url")

    if browser.lower() == "chrome":
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service)
    else:
        raise Exception("Browser not supported")

    driver.maximize_window()
    driver.get(url)

    logger.info(f"Navigated to URL: {url}")

    yield driver

    logger.info("Closing browser")
    driver.quit()'''''

#To check cross browser testing use below code:
#For cross browser just changes in the confest.py file use below code to run test case.

import pytest
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService

def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        help="Browser to run test"
    )

@pytest.fixture()
def setup(request):

    browser = request.config.getoption("--browser")

    if browser == "chrome":
        driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))

    elif browser == "firefox":
        driver = webdriver.Firefox(service=FirefoxService(GeckoDriverManager().install()))

    else:
        print("Browser not supported, launching Chrome")
        driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))

    driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    driver.maximize_window()

    yield driver
    driver.quit()