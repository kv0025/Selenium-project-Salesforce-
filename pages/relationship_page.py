from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support import expected_conditions as EC

from utils.helper import (
    click,
    switch_to_frame,
    type_text,
    click_next,
    click_save,
    navigate_to_custom_field_page
)

class RelationshipFieldPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)
    
    def create_relationship_field(self, object_name, field_name, field_type, related_object):

        field_mapping = {
            "Lookup Relationship": "Y",
            "Master Detail Relationship": "Y_MD"
        }

        field_value = field_mapping[field_type]

        navigate_to_custom_field_page(self.driver,self.wait,object_name)

        switch_to_frame(self.driver, self.wait, "//iframe[contains(@title,'New Custom Field')]")
        click(self.wait, (By.XPATH, "//input[@name='dtype' and @value='"+field_value+"']"))
        click_next(self.wait)

        switch_to_frame(self.driver, self.wait, "//iframe[contains(@title,'New Relationship')]")
        related_list = Select(self.wait.until(EC.presence_of_element_located((By.XPATH, "//select[@name='DomainEnumOrId']"))))
        related_list.select_by_visible_text(related_object)
        click_next(self.wait)

        switch_to_frame(self.driver, self.wait, "//iframe[contains(@title,'New Relationship')]")
        type_text(self.wait,(By.XPATH, "//input[@name='MasterLabel']"),field_name)
        click_next(self.wait)

        switch_to_frame(self.driver, self.wait, "//iframe[contains(@title,'New Relationship')]")
        click_next(self.wait)
        
        switch_to_frame(self.driver, self.wait, "//iframe[contains(@title,'New Relationship')]")
        click_next(self.wait)

        switch_to_frame(self.driver, self.wait, "//iframe[contains(@title,'New Relationship')]")
        click_save(self.wait)