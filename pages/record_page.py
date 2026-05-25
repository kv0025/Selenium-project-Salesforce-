from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

from utils.helper import click, type_text

class RecordPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)   

    def create_record(self, plural_name, record_name):

        base_url = self.driver.current_url.split("/lightning")[0]
        self.driver.get(f"{base_url}/lightning/o/{plural_name}/new")

        click(self.wait, (By.XPATH, "//button[@title='App Launcher']"))
        type_text(self.wait, (By.XPATH, "//input[@placeholder='Search apps and items...']"), plural_name )
        click(self.wait, (By.XPATH, "//b[text()='" + plural_name + "']"))
        click(self.wait, (By.XPATH, "//div[@title='New']"))
        type_text(self.wait, (By.XPATH, "//input[@name='Name']"), record_name)
        click(self.wait, (By.XPATH, "//button[@name='SaveEdit']"))   