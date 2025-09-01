from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from utilities.no_data_pop_message import pop_Message
from locators.locators import Locators
from utilities.screenshot_utils import ScreenshotUtils
import time


class PlanningValidatedPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Locators.attent)
        self.screenshot = ScreenshotUtils(driver)
        

    # === LOCATORS ===
    TITLE_HEADER = (By.XPATH, "//h1[contains(text(),'Planning missions validated')]")
    SCHEDULE_AREA = (By.CLASS_NAME, "schedule-area")

    # === METHODS ===

    def wait_for_page(self):
        """Wait for the planning validated page to be loaded."""
        try:
            self.wait.until(EC.visibility_of_element_located(self.TITLE_HEADER))
            print("[INFO] Planning page loaded.")
        except TimeoutException:
            print("[ERROR] Planning missions validated page did not load in time.")
            self.screenshot.capture("planning_page_load_failed")
            raise

    def capture_full_planning_screenshot(self):
        """Scroll to schedule and capture screenshot."""
        try:
            schedule = self.wait.until(EC.presence_of_element_located(self.SCHEDULE_AREA))
            self.driver.execute_script("arguments[0].scrollIntoView();", schedule)
              # Optional wait for animation/rendering
            self.screenshot.take_screenshot("planning_missions_validated")
            print("[INFO] Planning screenshot captured.")
        except TimeoutException:
            print("[ERROR] Could not locate schedule area.")
            self.screenshot.capture("planning_schedule_not_found")
            raise

    def automate_planning_view(self):
        """Main method to automate viewing the planning."""
        try:
            self.wait_for_page()
            self.capture_full_planning_screenshot()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            print(f"[ERROR] Planning automation failed: {e}")
            raise
