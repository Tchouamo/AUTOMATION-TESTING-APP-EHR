from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from utilities.no_data_pop_message import pop_Message
from locators.locators import Locators
from utilities.screenshot_utils import ScreenshotUtils
import time

class EmployeeStatusPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Locators.attent)
        self.picture = ScreenshotUtils(driver)
        self.no_data = pop_Message(driver)

        # Search Fields
        self.code_field = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[1]/input'
        self.heading_field = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[2]/input'
        self.search_button = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[3]/button'

        # Add Fields
        self.add_button = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[1]/button'
        self.add_code_field = '//*[@id="statutEmploye"]/div/div/form/div[2]/div/div/div[1]/input'
        self.add_intitule_field = '//*[@id="statutEmploye"]/div/div/form/div[2]/div/div/div[2]/input'
        self.save_button = '//*[@id="statutEmploye"]/div/div/form/div[3]/div/button[2]'

    def search_employee_status(self, code='', heading=''):
        try:
            if code:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, self.code_field)))
                input.clear()
                input.send_keys(code)
            if heading:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, self.heading_field)))
                input.clear()
                input.send_keys(heading)

            self.wait.until(EC.element_to_be_clickable((By.XPATH, self.search_button))).click()
            return False
        except Exception as e:
            self.no_data.check_and_handle_popup()
            raise e

    def add_employee_status(self, code, heading):
        try:
            self.wait.until(EC.element_to_be_clickable((By.XPATH, self.add_button))).click()
            self.wait.until(EC.presence_of_element_located((By.XPATH, self.add_code_field))).send_keys(code)
            self.wait.until(EC.presence_of_element_located((By.XPATH, self.add_intitule_field))).send_keys(heading)
            wait =self.wait
            button = wait.until(EC.element_to_be_clickable((By.XPATH, self.save_button)))
            button.click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e
            
            

    def consult_employee_status(self, code):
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

    def modify_employee_status(self, code='', new_intitule=''):
        try:
            row = self.no_data._find_row(code)
            if not row:
                raise Exception("Employee Status not found")
            row.find_element(By.CSS_SELECTOR, Locators.modify_icon).click()
            if code:
                code_input = self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="statutEmploye"]/div/div/form/div[2]/div/div/div[1]/input')))
                code_input.clear()
                code_input.send_keys(code)
            if new_intitule:
                intitule_input = self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="statutEmploye"]/div/div/form/div[2]/div/div/div[2]/input')))
                intitule_input.clear()
                intitule_input.send_keys(new_intitule)
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="statutEmploye"]/div/div/form/div[3]/div/button[2]'))).click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e
            
            

    def delete_employee_status(self, code):
        try:
            row = self.no_data._find_row(code)
            row.find_element(By.CSS_SELECTOR, Locators.delete_icon).click()
            yes_button = self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/div/div[2]/div/div/div/div/div[4]/button[1]')))
            yes_button.click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e
