import os
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from utilities.screenshot_utils import ScreenshotUtils
from selenium.webdriver.common.keys import Keys
from utilities.no_data_pop_message import pop_Message
from locators.locators import Locators
import time

class Function_Page:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Locators.attent)
        self.picture = ScreenshotUtils(driver)
        self.no_data = pop_Message(driver)
        self.no_data = pop_Message(driver)

        # Locators
        self.search_button = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[3]/button'
        self.code_input = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[1]/input'
        self.designation_input = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[2]/input'

        # Add
        self.add_button = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[1]/button'
        self.save_button = '//*[@id="fonction"]/div/div/form/div[3]/div/button[2]'
        
    def search(self, code="", designation=""):
        try:
            if code:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, self.code_input)))
                input.clear()
                input.send_keys(code)
            if designation:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, self.designation_input)))
                input.clear()
                input.send_keys(designation)

            self.wait.until(EC.element_to_be_clickable((By.XPATH, self.search_button))).click()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            self.no_data.check_and_handle_popup()
            raise e

    def consult(self, code):
        try:
            row = self.no_data._find_row(code)
            if not row:
                return False
            row.find_element(By.CSS_SELECTOR, Locators.consult_icon).click()
            
            self.picture.take_screenshot(f"{code}_consult")
            wait = WebDriverWait(self.driver, Locators.attent)
            close_button = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, 'close')))
            close_button.click()
            return True
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e
        
    def delete(self, code):
        try:
            row = self.no_data._find_row(code)
            if not row:
                raise Exception("Expense not found")
            row.find_element(By.CSS_SELECTOR, Locators.delete_icon).click()
            yes_btn = self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/div/div[2]/div/div/div/div/div[4]/button[1]')))
            yes_btn.click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            
            
            raise e

    def set_toggle_value(self, desired_value):
        """
        Sets the toggle to 'Yes' only if it's currently set to 'No'.
        Does nothing if toggle is already in the desired state.

        Args:
            desired_value (str): Desired state of toggle, either 'Yes' or 'No'
        """
        
        # Locate the checkbox input
        checkbox = self.wait.until(EC.presence_of_element_located((By.ID, "togBtn")))
        is_checked = checkbox.is_selected()  # True means "Yes", False means "No"
        if desired_value == "Yes" and not is_checked:
            # Click the slider to turn it on
            slider = checkbox.find_element(By.XPATH, "./following-sibling::div")
            self.driver.execute_script("arguments[0].scrollIntoView(true);", slider)
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="togBtn"]/following-sibling::div'))).click()
            time.sleep(0.5)  # Allow time for animation



    def modify(self, code='', designation='', parent_func='', eval_func=''):
        try:
            row = self.no_data._find_row(code)
            if not row:
                raise Exception("Function found")
            row.find_element(By.CLASS_NAME, "fa-edit").click()

            if designation:
                input = self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="fonction"]/div/div/form/div[2]/div/div[1]/div[2]/translations/div[2]/div/input')))
                input.clear()
                input.send_keys(designation)

            if parent_func:
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="fonction"]/div/div/form/div[2]/div/div[1]/div[3]/select-fonction/div/div[1]'))).click()
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="fonction"]/div/div/form/div[2]/div/div[1]/div[3]/select-fonction/div/div[1]/input'))).send_keys(parent_func, Keys.ENTER)

            if eval_func:
                self.set_toggle_value(eval_func)
                
            self.no_data.scroll_to_bottom()
            save_button = self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="fonction"]/div/div/form/div[3]/div/button[2]')))
            save_button.click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e
            
    def add(self, code, designation, parent_func, eval_func):
        try:
            self.wait.until(EC.presence_of_element_located((By.XPATH, self.add_button))).click()
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="fonction"]/div/div/form/div[2]/div/div[1]/div[1]/input'))).send_keys(code)
            self.wait.until(EC.presence_of_element_located((By.NAME, 'en'))).send_keys(designation)
            self.no_data._select_by_enter('//*[@id="fonction"]/div/div/form/div[2]/div/div[1]/div[3]/select-fonction/div/div[1]/input', parent_func)
            self.set_toggle_value(eval_func)
            self.no_data.scroll_to_bottom()
            save_button = self.wait.until(EC.element_to_be_clickable((By.XPATH, self.save_button)))
            save_button.click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e
            