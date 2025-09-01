from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from utilities.screenshot_utils import ScreenshotUtils
from utilities.no_data_pop_message import pop_Message
from locators.locators import Locators
import time

class fillierePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Locators.attent)
        self.picture = ScreenshotUtils(driver)
        self.no_data = pop_Message(driver)
        # Consult
        self.consult_icon="/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div/table/tbody/tr/td[3]/a/i"
        # Delete
        self.delete_icon="/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div/table/tbody/tr/td[5]/a/i"
        self.delete_confirm_button="/html/body/div/div[2]/div/div/div/div/div[4]/button[1]"

    def search(self, code='', designation=''):
        try:
            if code:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[1]/input')))
                input.clear()
                input.send_keys(code)
            if designation:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[2]/div/input')))
                input.clear()
                input.send_keys(designation)
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[3]/button'))).click()
            return False
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            self.no_data.check_and_handle_popup()
            raise e

    def add(self, designation):
        try:
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[1]/button'))).click()
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="filiere"]/div/div/form/div[2]/div/div/div/input'))).send_keys(designation)
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="filiere"]/div/div/form/div[3]/div/button[2]'))).click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e

    def consult(self, code):
        try:
            row = self.no_data._find_row(code)
            if not row:
                return False
            row.find_element(By.XPATH, self.consult_icon).click()
            
            self.picture.take_screenshot(f"{code}_consult")
            close_button = self.wait.until(EC.element_to_be_clickable((By.CLASS_NAME, 'close')))
            close_button.click()
            return True
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e
        
    def delete(self, code):
        try:
            row = self.no_data._find_row(code)
            row.find_element(By.XPATH, self.delete_icon).click()
            yes_btn = self.wait.until(EC.element_to_be_clickable((By.XPATH, self.delete_confirm_button)))
            yes_btn.click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            self.no_data.close_success_popup_if_visible()
            raise e
        
    def modify(self, code='', designation=''):
        try:
            row = self.no_data._find_row(code)
            row.find_element(By.CSS_SELECTOR, Locators.modify_icon).click()

            type_input = self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="filiere"]/div/div/form/div[2]/div/div/div/input')))
            type_input.clear()
            type_input.send_keys(designation)

            # Save
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="filiere"]/div/div/form/div[3]/div/button[2]'))).click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            
            raise e
