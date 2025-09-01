import os
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.keys import Keys
from utilities.screenshot_utils import ScreenshotUtils
from locators.locators import Locators
from utilities.no_data_pop_message import pop_Message
import time

class Contract_Page:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Locators.attent)
        self.picture = ScreenshotUtils(driver)
        self.no_data = pop_Message(driver)

    def search(self, employee="", contract_type=""):
        try:
            if employee:
                self.no_data._select_by_enter('/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[1]/select-employe/div/div[1]/input', employee)
            if contract_type:
                self.no_data._select_by_enter('/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[2]/enum-select/div/div[1]/input', contract_type)
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[3]/button'))).click()
        except:
            self.no_data.check_and_handle_popup()

    def consult(self, employeeId, contract):
        try:
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div/table/tbody/tr/td[9]/a'))).click()   
            self.picture.take_screenshot(f"{employeeId}_contract_{contract}_consult")
            close_button = self.wait.until(EC.element_to_be_clickable((By.CLASS_NAME, 'close')))
            close_button.click()
            return True
        except Exception as e:
            self.no_data.handle_error_popup()
            raise e
    
    def delete(self):
        try: 
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div/table/tbody/tr/td[11]/a'))).click()
            yes_btn = self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/div/div[2]/div/div/div/div/div[4]/button[1]')))
            yes_btn.click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e
        
    def download(self):
        try:
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div/table/tbody/tr/td[8]/a'))).click()
            self.no_data.close_success_popup_if_visible()   
        except Exception as e:
            self.no_data.handle_error_popup()
            raise e
        
    def modify(self, new_type='', startDate='', DateFin='', file='', motif=''):
        try:
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div/table/tbody/tr/td[10]/a'))).click()
            if new_type:
                dropdown = self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="contrat"]/div/div/form/div[2]/div/div[1]/div[2]/async-enum-select/div/div[1]')))
                dropdown.click()
                # Find and click the desired option
                if new_type=='CDD':
                    self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="contrat"]/div/div/form/div[2]/div/div[1]/div[2]/async-enum-select/div/div[2]/div/div/div[3]/div'))).click()
                elif new_type =='CDI':
                    self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="contrat"]/div/div/form/div[2]/div/div[1]/div[2]/async-enum-select/div/div[2]/div/div/div[4]/div'))).click()
                else:
                    self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="contrat"]/div/div/form/div[2]/div/div[1]/div[2]/async-enum-select/div/div[2]/div/div/div[5]/div'))).click()
            if startDate:
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="contrat"]/div/div/form/div[2]/div/div[1]/div[3]/p/input'))).send_keys(startDate)
            if DateFin:
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="contrat"]/div/div/form/div[2]/div/div[1]/div[4]/p/input'))).send_keys(DateFin)
            if file:
                file_input = self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='file']")))
                file_input.send_keys(file)
            if motif:
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="contrat"]/div/div/form/div[2]/div/div[2]/div/button'))).click()
                self.no_data._select_by_enter('//*[@id="contrat"]/div/div/form/div[2]/div/div[1]/div[6]/async-enum-select/div/div[1]/input', motif)
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="contrat"]/div/div/form/div[3]/div/button[2]'))).click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.handle_error_popup()
            raise e

    def add(self, employee='', type='', startDate='', DateFin='', file=''):
        try:
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[1]/button'))).click()
            
            self.no_data._select_by_enter('//*[@id="contrat"]/div/div/form/div[2]/div/div/div[1]/select-employe/div/div[1]/input', employee)
            self.no_data._select_by_enter('//*[@id="contrat"]/div/div/form/div[2]/div/div/div[2]/async-enum-select/div/div[1]/input', type)
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="contrat"]/div/div/form/div[2]/div/div/div[3]/p/input'))).send_keys(startDate)
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="contrat"]/div/div/form/div[2]/div/div/div[4]/p/input'))).send_keys(DateFin)
            
            if file:
                file_input = self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='file']")))
                file_input.send_keys(file)
            
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="contrat"]/div/div/form/div[3]/div/button[2]'))).click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.handle_error_popup()
            raise e

    def _select_by_type(self, xpath, value):
        dropdown = self.wait.until(EC.element_to_be_clickable((By.XPATH, xpath)))
        dropdown.click()

        value = value.strip().lower()

        # Get dropdown options
        options = self.wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "ui-select-choices-row-inner")))
        if value == "cdd":
            options[1].click()
        elif value == "cdi":
            options[2].click()
        else:
            options[3].click()
