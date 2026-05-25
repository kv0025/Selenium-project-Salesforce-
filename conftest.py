from email import parser

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager

from pages.login import LoginPage


@pytest.fixture(scope="function")
def browserInstance():

    service = Service(ChromeDriverManager().install())
    brave_path = (r"C:\Users\verma\AppData\Local\BraveSoftware\Brave-Browser\Application\brave.exe")
    options = Options()

    options.binary_location = brave_path
    options.add_argument("--disable-notifications")
    options.add_argument(r"--user-data-dir=C:\selenium-profile")

    driver = webdriver.Chrome(service=service,options=options)

    driver.maximize_window()
    driver.implicitly_wait(5)
    yield driver
    driver.quit()


def pytest_addoption(parser):

    parser.addoption("--objectname", action="store")
    parser.addoption("--pluralname", action="store")
    parser.addoption("--tabstyle", action="store")

    parser.addoption("--fieldname", action="store")
    parser.addoption("--fieldtype", action="store")

    parser.addoption("--length", action="store")
    parser.addoption("--decimal", action="store")
    parser.addoption("--picklistvalues", action="store")
    parser.addoption("--relatedobject", action="store")

    parser.addoption("--recordname", action="store")


@pytest.fixture(scope="function")
def loggedInDriver(browserInstance):

    driver = browserInstance
    driver.implicitly_wait(6)

    login = LoginPage(driver)
    login.login()

    yield driver