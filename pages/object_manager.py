from concurrent.futures import wait

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

from utils.helper import click, switch_to_frame, type_text

class ObjectManagerPage:
    def __init__(self, driver):

        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def create_object(self, object_name, plural_name, tab_style):

        base_url = self.driver.current_url.split("/lightning")[0]

        self.driver.get(f"{base_url}/lightning/setup/ObjectManager/home")

        
        click(self.wait, (By.XPATH, "//span[text()='Create']"))
        click(self.wait, (By.XPATH, "//span[text()='Custom Object']"))

        switch_to_frame(self.driver, self.wait, "//iframe[contains(@title,'New Custom Object')]")
        
        type_text(self.wait, (By.XPATH, "//input[@name='MasterLabel']"), object_name)
        type_text(self.wait, (By.XPATH, "//input[@name='PluralLabel']"), plural_name)

        click(self.wait, (By.XPATH,"//input[@name='options_20']"))
        click(self.wait, (By.XPATH, "//input[@name='CreateTab']"))
        click(self.wait, (By.XPATH, "//input[@name = 'save']"))

        switch_to_frame(self.driver, self.wait, "//iframe[contains(@title,'New Custom Object Tab')]")
        click(self.wait, (By.XPATH,"//img[contains(@title,'Tab Style Lookup')]"))
        
        window_opened = self.driver.window_handles[1]
        self.driver.switch_to.window(window_opened)

        click(self.wait, (By.XPATH,"//div[text()='"+tab_style+"']"))
        
        self.driver.switch_to.window(self.driver.window_handles[0])

        switch_to_frame(self.driver, self.wait, "//iframe[contains(@title,'New Custom Object Tab')]")
        click(self.wait, (By.XPATH, "//input[@name='goNext']"))

        switch_to_frame(self.driver, self.wait, "//iframe[contains(@title,'New Custom Object Tab')]")
        click(self.wait, (By.XPATH, "//input[@name='goNext']"))

        switch_to_frame(self.driver, self.wait, "//iframe[contains(@title,'Salesforce - Developer')]")
        click(self.wait, (By.XPATH, "//input[@name='save']"))

    def search_object(self, object_name):
        
        base_url = self.driver.current_url.split("/lightning")[0]
        self.driver.get(f"{base_url}/lightning/setup/ObjectManager/home")

        type_text(self.wait, (By.XPATH, "//input[@id='globalQuickfind']"), object_name)
        try:
            self.wait.until(
                EC.visibility_of_element_located((By.LINK_TEXT, object_name))
            )
            print(f"✅ Object '{object_name}' found", flush=True)

        except TimeoutException:
            print(f"❌ Object '{object_name}' NOT found", flush=True)