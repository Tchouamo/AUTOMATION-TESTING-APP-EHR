from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from utilities.screenshot_utils import ScreenshotUtils
from selenium.webdriver.common.keys import Keys
from locators.locators import Locators
class toggle():
    def __init__(self, driver):
        self.driver = driver
        self.picture = ScreenshotUtils(driver)
        self.wait = WebDriverWait(driver, Locators.attent)

    def set_toggle_state(self, desired_state="Yes"):
        """
        Ensure the toggle is set to the desired state (Yes/No).
        If current state does not match desired, click to toggle.
        """
        try:
            toggle = self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, '.slider.round')))
            current_state = toggle.text.strip()

            if current_state != desired_state:
                toggle.click()  # Toggle to switch the state
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            self.picture.take_screenshot("toggle_error")
            print(f"[Toggle Error] Failed to set toggle to {desired_state}: {e}")
            raise

    def set_check_toggle(self, desired_state="Yes"):
        """
        Ensure the toggle is set to the desired state ("Yes" = checked, "No" = unchecked).
        If current state does not match desired, click to toggle.
        """
        try:
            # Locate the checkbox input inside the switch
            toggle_input = self.wait.until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "label.switch input[type='checkbox']"))
            )
            
            # Get the current state from the 'checked' attribute
            is_checked = toggle_input.is_selected()
            
            # Decide what state we want
            desired_checked = desired_state.strip().lower() == "yes"
            
            # Click only if the state is different
            if is_checked != desired_checked:
                self.driver.execute_script("arguments[0].click();", toggle_input)
            
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            self.picture.take_screenshot("toggle_error")
            print(f"[Toggle Error] Failed to set toggle to {desired_state}: {e}")
            raise
