from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import time
from utils.config_reader import USERNAME, PASSWORD, URL


class LoginPage:

    def __init__(self, driver):
        self.driver = driver


    def login(self):
        
        wait = WebDriverWait(self.driver, 300)

        self.driver.get(URL)

        self.driver.find_element(By.ID,"username").send_keys(USERNAME)
        self.driver.find_element(By.ID,"password").send_keys(PASSWORD)
        self.driver.find_element(By.ID,"Login").click()

        print("✅ LOGIN CLICKED")

        try:

            # Wait briefly to check if OTP page appears
            otp_box = WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located((By.ID, "emc"))
            )

            print("OTP PAGE DETECTED")
            print("Enter OTP manually")

            start_time = time.time()

            while time.time() - start_time < 300:

                # CASE 1:
                # User already clicked verify manually
                if "lightning" in self.driver.current_url.lower():

                    print("✅ OTP VERIFIED MANUALLY")
                    return

                entered_otp = otp_box.get_attribute("value")

                # CASE 2:
                # User entered OTP but did not click verify
                if entered_otp and len(entered_otp) == 6:

                    print("✅ OTP ENTERED")

                    try:

                        verify_button = self.driver.find_element(
                            By.ID,
                            "save"
                        )

                        verify_button.click()

                        print("✅ VERIFY BUTTON CLICKED BY AUTOMATION")

                    except:
                        pass

                time.sleep(2)

            raise Exception("❌ OTP verification timeout")

        except TimeoutException:

            print("✅ No OTP required")

        # Final wait for successful login
        wait.until(
            lambda d: "lightning" in d.current_url.lower()
        )

        print("✅ LOGIN SUCCESSFUL")