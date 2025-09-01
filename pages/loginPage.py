from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.locators import Locators
from utilities.screenshot_utils import ScreenshotUtils
from selenium.common.exceptions import TimeoutException
import time 

class Login():
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Locators.attent)
        self.emplopyee_field = Locators.employee_field
        self.password_field = Locators.password_field
        self.connection_button = Locators.connection_button
        self.exercise_field = Locators.exercise_field
        self.see_password = Locators.see_password
        self.forgot_pass_link = Locators.forgot_password_link
        self.alert_ok_button = Locators.alert_ok_button
        self.picture = ScreenshotUtils(driver)
        self.connection_error_box = 'ng-confirm-box-p col-md-4 col-md-offset-4 col-sm6 col-sm-offset-3 col-xs-10 col-xs-offset-1'

    def click_connection_button(self):
        element = self.wait.until(EC.presence_of_element_located((By.TAG_NAME, self.connection_button)))
        element.click()
    
        try:
            # Wait for the error element to appear
            error_element = self.wait.until(EC.presence_of_element_located((By.CLASS_NAME, self.connection_error_box)))
        
            # If the element appears, connection failed - take screenshot
            if error_element:
                
                self.picture.take_screenshot("connection_failed")
                print("[Connection Failed] Error element detected - Screenshot taken")
                return False
            
        except TimeoutException:
            # No error element found, connection successful
            print("[Login Successful] No error element detected")
            return True
    
    def enter_employeeID_fields(self, employee):
        self.wait.until(EC.presence_of_element_located((By.ID, self.emplopyee_field))).send_keys(employee)
    
    def enter_password(self, password):
        self.wait.until(EC.presence_of_element_located((By.ID, self.password_field))).send_keys(password)

    def enter_exercise(self, exercise):
        self.wait.until(EC.presence_of_element_located((By.CLASS_NAME, self.exercise_field))).send_keys(exercise)
    
    def click_see_password(self):
        element = self.wait.until(EC.presence_of_element_located((By.CLASS_NAME, self.see_password)))
        element.click()
    
    def click_forgot_password(self):
        element = self.wait.until(EC.presence_of_element_located((By.CLASS_NAME, self.forgot_pass_link)))
        element.click()

