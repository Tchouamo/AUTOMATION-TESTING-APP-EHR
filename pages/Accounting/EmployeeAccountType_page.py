import os
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from utilities.screenshot_utils import ScreenshotUtils
from utilities.no_data_pop_message import pop_Message
from locators.locators import Locators
import time

class EmployeeAccount_Page:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Locators.attent)
        self.picture = ScreenshotUtils(driver)
        self.no_data = pop_Message(driver)

        #LOCATORS
        self.delete_icon = '.fa-trash.icon-color-delete'
        self.modify_icon = '.fa-edit.icon-color-edit'
        self.delete_confirm_button = '//button[@class="btn btn-red"]'
        self.consult_icon = '.fa-file-text-o.icon-color-info'


    def search(self, code="", designation=""):
        try:
            if code:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[1]/input')))
                input.clear
                input.send_keys(code)
            if designation:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[2]/input')))
                input.clear()
                input.send_keys(designation)
            self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[3]/button'))).click()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            self.no_data.check_and_handle_popup()
            raise e

    def consult(self, code):
        try:
            row = self.no_data._find_row(code)
            if not row:
                raise Exception("Employee Account not found")
            row.find_element(By.CLASS_NAME, "fa-info-circle").click()
            self.picture.take_screenshot(f"{code}_consult")
            close_button = self.wait.until(EC.element_to_be_clickable((By.CLASS_NAME, 'close')))
            close_button.click()
            return True
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e

    def modify(self, code='', designation='', suffix='', montantArrondi='', SensArrondi=''):
        try:
            row = self.no_data._find_row(code)
            if not row:
                raise Exception("Employee Account not found")
            row.find_element(By.CLASS_NAME, "fa-edit").click()

            if code:
                code_input = self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="code"]')))
                code_input.clear()
                code_input.send_keys(code)

            if designation:
                designation_input = self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="typeCompte"]/div/div/form/div[2]/div/div[1]/div[2]/input')))
                designation_input.clear()
                designation_input.send_keys(designation)

            if suffix:
                suffix_input = self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="suff"]')))
                suffix_input.clear()
                suffix_input.send_keys(suffix)
            
            if montantArrondi:
                montant_input = self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="typeCompte"]/div/div/form/div[2]/div/div[2]/div[2]/input')))
                montant_input.clear()
                montant_input.send_keys(montantArrondi)
            
            if SensArrondi:
                sens_input = self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="typeCompte"]/div/div/form/div[2]/div/div[2]/div[3]/input')))
                sens_input.clear()
                sens_input.send_keys(SensArrondi)

            # Save
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="typeCompte"]/div/div/form/div[3]/div/button[2]'))).click()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e


    def delete(self, code):
        try:
            row = self.no_data._find_row(code)
            if not row:
                raise Exception("Employee Account not found")
            row.find_element(By.CLASS_NAME, "fa-trash").click()
            yes_btn = self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/div/div[2]/div/div/div/div/div[4]/button[1]')))
            yes_btn.click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()        
            raise e

    def add(self, code='', designation='', suffix='', montantArrondi='', SensArrondi=''):
        try:
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[1]/button'))).click()
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="code"]'))).send_keys(code)
            if suffix:
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="typeCompte"]/div/div/form/div[2]/div/div[1]/div[2]/input'))).send_keys(designation)
            if montantArrondi:    
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="suff"]'))).send_keys(suffix)
            if montantArrondi:    
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="typeCompte"]/div/div/form/div[2]/div/div[2]/div[2]/input'))).send_keys(montantArrondi)
            if SensArrondi:
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="typeCompte"]/div/div/form/div[2]/div/div[2]/div[3]/input'))).send_keys(SensArrondi)
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="typeCompte"]/div/div/form/div[3]/div/button[2]'))).click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e
            
            