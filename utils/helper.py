from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def type_text(wait, locator, text):

    wait.until(
        EC.visibility_of_element_located(locator)
    ).send_keys(text)

def click(wait, locator):

    wait.until(
        EC.element_to_be_clickable(locator)
    ).click()



def switch_to_frame(driver, wait, frame_xpath):

    driver.switch_to.default_content()

    wait.until(
        EC.frame_to_be_available_and_switch_to_it(
            (By.XPATH, frame_xpath)
        )
    )

def navigate_to_custom_field_page(
        driver,
        wait,
        object_name):

    base_url = driver.current_url.split("/lightning")[0]

    driver.get(
        f"{base_url}/lightning/setup/ObjectManager/home"
    )

    type_text(
        wait,
        (By.XPATH, "//input[@id='globalQuickfind']"),
        object_name
    )

    click(wait, (By.LINK_TEXT, object_name))

    click(wait, (By.LINK_TEXT, "Fields & Relationships"))

    click(wait, (By.XPATH, "//button[@title='Custom Field']"))

def click_next(wait):
    click(wait, (By.XPATH, "//input[@name='goNext']"))

def click_save(wait):
    click(wait, (By.XPATH, "//input[@name='save']"))