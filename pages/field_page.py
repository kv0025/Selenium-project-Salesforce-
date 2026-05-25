from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

from utils.helper import (
    click,
    switch_to_frame,
    type_text,
    click_next,
    click_save,
    navigate_to_custom_field_page
)

from utils.field_config import FIELD_CONFIG

class FieldPage:
    def __init__(self, driver):

        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def create_field(self, object_name, field_name, field_type, length, decimal, picklist_values):

        field_data = FIELD_CONFIG.get(field_type)
        if not field_data:
            raise Exception(f"{field_type} not supported")
        field_value = field_data["value"]
        extra_fields = field_data["extra_fields"]

        navigate_to_custom_field_page(self.driver,self.wait,object_name)

        switch_to_frame(self.driver, self.wait, "//iframe[contains(@title,'New Custom Field')]")
        click(self.wait, (By.XPATH, f"//input[@name='dtype' and @value='{field_value}']"))
        click_next(self.wait)

        switch_to_frame(self.driver, self.wait, "//iframe[contains(@title,'New Custom Field')]")

        type_text(self.wait, (By.XPATH, "//input[@name='MasterLabel']"), field_name)

        if "Length" in extra_fields:
            type_text(self.wait,(By.XPATH, "//input[@name='Length']"),length)

        if "DecimalPlaces" in extra_fields:
            type_text(self.wait,(By.XPATH, "//input[@name='DecimalPlaces']"),decimal)

        if "PicklistValues" in extra_fields:
            click(self.wait,(By.XPATH, "//input[@value='LOCAL_PICKLIST']"))
            type_text(self.wait,(By.XPATH, "//textarea[@name='ptext']"),picklist_values)
        
        if "DisplayFormat" in extra_fields:
            type_text(self.wait,(By.XPATH, "//input[@name='AutoNumberMask']"), str(field_name[0].upper()) + "-" + "{" + "0000" + "}")

        if "StartingNumber" in extra_fields:
            type_text(self.wait,(By.XPATH, "//input[@name='startNum']"), "1")
        
        click_next(self.wait)

        switch_to_frame(self.driver, self.wait, "//iframe[contains(@title,'New Custom Field')]")
        click_next(self.wait)

        switch_to_frame(self.driver, self.wait, "//iframe[contains(@title,'New Custom Field')]")
        click_save(self.wait)