from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.locators import Locators
from utilities.screenshot_utils import ScreenshotUtils
from selenium.common.exceptions import TimeoutException
import time 

class img_profile_change_password_page():
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Locators.attent)
        self.current_password_field = '/html/body/ui-view/ui-view/div/div/div[1]/div[2]/div/form/div/div[2]/div[1]/input'
        self.new_password_field = '/html/body/ui-view/ui-view/div/div/div[1]/div[2]/div/form/div/div[3]/div[1]/input'
        self.confirm_password_field = '/html/body/ui-view/ui-view/div/div/div[1]/div[2]/div/form/div/div[4]/div[1]/input' 
        self.Change_password = Locators.connection_button
        self.see_password = '/html/body/ui-view/ui-view/div/div/div[1]/div[2]/div/form/div/div[2]/div/span[2]'
        self.alert_ok_button = Locators.alert_ok_button
        self.picture = ScreenshotUtils(driver)
        self.error_box = 'ng-confirm-box-p col-md-6 col-md-offset-3'
        self.field_not_entered_error = 'ng-binding ng-scope'
        self.cancel_button = '/html/body/ui-view/ui-view/div/div/div[1]/div[2]/div/form/div/div[5]/a'
        self.confirm = '/html/body/ui-view/ui-view/div/div/div[1]/div[2]/div/form/div/button'

    def click_Change_password(self):
        element = self.wait.until(EC.presence_of_element_located((By.TAG_NAME, self.Change_password)))
        element.click()
        ok_but = self.wait.until(EC.presence_of_element_located((By.TAG_NAME, 'button')))
        ok_but.click()
        
    
    def enter_current_password(self, password):
        self.wait.until(EC.presence_of_element_located((By.XPATH, self.current_password_field))).send_keys(password)
        self.field_not_entered()

    def enter_new_password(self, password):
        self.wait.until(EC.presence_of_element_located((By.XPATH, self.new_password_field))).send_keys(password)
        self.field_not_entered()

    def confirm_password(self, password):
        self.wait.until(EC.presence_of_element_located((By.XPATH, self.confirm_password_field))).send_keys(password)
        self.field_not_entered()
        
    def click_see_password(self):
        element = self.wait.until(EC.presence_of_element_located((By.XPATH, self.see_password)))
        element.click()

    def click_cancel_link(self):
        element = self.wait.until(EC.presence_of_element_located((By.XPATH, self.cancel_button)))
        element.click()
    
    def field_not_entered(self):
        """Check if there is an empty field error and take a screenshot"""
        try:
            # Wait for the field not entered error element to appear
            error_element = self.wait.until(EC.presence_of_element_located((By.CLASS_NAME, self.field_not_entered_error)))
            
            # If the element appears, take screenshot
            if error_element:
                
                self.picture.take_screenshot("Field_Not_Entered_Error")
                print("[Field Not Entered] Empty field error detected - Screenshot taken")
                return True
                
        except TimeoutException:
            # No error element found
            print("[Field Not Entered] No empty field error detected")
            return False