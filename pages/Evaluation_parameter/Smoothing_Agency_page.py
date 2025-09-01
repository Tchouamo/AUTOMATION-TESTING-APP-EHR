import os
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from utilities.screenshot_utils import ScreenshotUtils
from utilities.no_data_pop_message import pop_Message
from locators.locators import Locators
from selenium.webdriver.common.keys import Keys
import time

class SmoothingAgency_Page:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Locators.attent)
        self.picture = ScreenshotUtils(driver)
        self.no_data = pop_Message(driver)

        # Locators
        self.search_button = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[3]/button'
        self.function_input = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[1]/select-fonction/div/div[1]/input'
        self.criterion_input = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[2]/select-indicateur/div/div[1]/input'

        # Add
        self.add_button = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[1]/button'
        self.save_button = '//*[@id="lissageParAgence"]/div/div/form/div[3]/div/button[2]'
        self.function_field = '//*[@id="lissageParAgence"]/div/div/form/div[2]/div/div[1]/div[1]/select-fonction/div/div[1]/input'
        self.criterion_field = '//*[@id="lissageParAgence"]/div/div/form/div[2]/div/div[1]/div[2]/div/div[1]/input'

        # Table rows
        self.delete_icon = '.fa-trash.icon-color-delete'
        self.modify_icon = '.fa-edit.icon-color-edit'
        self.delete_confirm_button = '//button[@class="btn btn-red"]'
        self.consult_icon = '.fa-file-text-o.icon-color-info'


    def search(self, function="", criterion=""):
        try:
            if function:
                self.no_data.check_and_handle_popup(self.function_input, function)
            if criterion:
                self.no_data.check_and_handle_popup(self.criterion_input, criterion)
            self.wait.until(EC.element_to_be_clickable((By.XPATH, self.search_button))).click()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            self.no_data.check_and_handle_popup()
            raise e

    def consult(self, function):
        try:
            row = self.no_data._find_row(function)
            if not row:
                self.picture.take_screenshot("Agency_not_found")
                return False
            row.find_element(By.CSS_SELECTOR, self.consult_icon).click()
            self.picture.take_screenshot(f"{function}_consult")
            close_button = self.wait.until(EC.element_to_be_clickable((By.CLASS_NAME, 'close')))
            close_button.click()
            return True
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e
        
    def delete(self, function):
        try:
            row = self.no_data._find_row(function)
            if not row:
                raise Exception("Agency not found")
            row.find_element(By.CSS_SELECTOR, self.delete_icon).click()
            yes_btn = self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, Locators.delete_confirm_button)))
            yes_btn.click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e


    def modify(self, function='', criterion=''):
        try:
            row = self.no_data._find_row(function)
            if not row:
                raise Exception("Agency not found")
            row.find_element(By.CSS_SELECTOR, self.modify_icon).click()

            if function:
                self.no_data._select_by_enter('//*[@id="lissageParAgence"]/div/div/form/div[2]/div/div[1]/div[1]/select-fonction/div/div[1]', function)
            if criterion:
                self.no_data._select_by_enter('//*[@id="lissageParAgence"]/div/div/form/div[2]/div/div[1]/div[2]/div/div[1]', criterion)
            # Save
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="lissageParAgence"]/div/div/form/div[3]/div/button[2]'))).click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e
            
    def add(self, function, criterion):
        try:
            self.wait.until(EC.presence_of_element_located((By.XPATH, self.add_button))).click()
            self.no_data._select_by_enter(self.function_field, function)
            self.no_data._select_by_enter(self.criterion_field, criterion)
            save_button = self.wait.until(EC.element_to_be_clickable((By.XPATH, self.save_button)))
            save_button.click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e
            
            