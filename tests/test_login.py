import allure
from pages.login_page import LoginPage
from utilities.screenshot import take_screenshot
from utilities.config_reader import get_config_value
from utilities.logger import get_logger

@allure.feature("Login Feature")
@allure.story("Valid Login Test")
def test_valid_login(setup):

    logger = get_logger()
    driver = setup
    login = LoginPage(driver)

    username = get_config_value("username")
    password = get_config_value("password")

    logger.info("Entering username")
    login.enter_username(username)

    logger.info("Entering password")
    login.enter_password(password)

    logger.info("Clicking login button")
    login.click_login()

    take_screenshot(driver, "valid_login")

    logger.info("Verifying dashboard URL")

    assert "dashboard" in driver.current_url.lower()

#To run the same code for checking cross browser testing use below commands in terminal:

#1.pytest -v --browser=chrome
#2.pytest -v --browser=firefox