import os
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from utilities.screenshot_utils import ScreenshotUtils
from utilities.no_data_pop_message import pop_Message
from selenium.webdriver.common.keys import Keys
from locators.locators import Locators
import time

class Assignment_Page:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Locators.attent)
        self.picture = ScreenshotUtils(driver)
        self.no_data = pop_Message(driver)

    def search(self, employee="", type_assignment=""):
        try:
            if employee:
                input=self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[1]/select-employe/div/div[1]')))
                input.click()
                self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[1]/select-employe/div/div[1]/input'))).send_keys(employee, Keys.ENTER)
            if type_assignment:
                self.no_data._select_by_enter('/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[2]/enum-select/div/div[1]/input', type_assignment)
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[3]/button'))).click()
        except: 
            self.no_data.check_and_handle_popup()

    def consult(self):
        try:
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div[1]/table/tbody/tr[1]/td[11]/a'))).click()
            self.picture.take_screenshot("assignment_consult")
            close_button = self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="affectation"]/div/div/form/div[3]/div/button')))
            close_button.click()
        except Exception as e:
            self.no_data.handle_error_popup()
            raise e
        
    def download(self):
        try:
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div[1]/table/tbody/tr[1]/td[9]/a'))).click()       
            self.no_data.close_success_popup_if_visible()
        except:
            self.no_data.handle_error_popup()

    def modify(self, type='', element='', ref_note='', startDate='', Effective_Date='', file='', salaire=''):
        try:
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div[1]/table/tbody/tr[1]/td[10]/a'))).click()

            # Modify contract type if provided
            if type:
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="affectation"]/div/div/form/div[2]/div/div/div[2]/async-enum-select/div/div[1]'))).click()
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="affectation"]/div/div/form/div[2]/div/div/div[2]/async-enum-select/div/div[1]/input'))).send_keys(type, Keys.ENTER)
            
            if element:
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="affectation"]/div/div/form/div[2]/div/div/div[3]/select-org/div/div[1]'))).click()
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="affectation"]/div/div/form/div[2]/div/div/div[3]/select-org/div/div[1]/input'))).send_keys(element, Keys.ENTER)
            
            if ref_note:
                type_input = self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="affectation"]/div/div/form/div[2]/div/div/div[4]/input')))
                type_input.clear()
                type_input.send_keys(ref_note)

            # Modify start date if provided
            if startDate:
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="affectation"]/div/div/form/div[2]/div/div/div[5]/p/input'))).send_keys(startDate)
            # Modify end date if provided
            if Effective_Date:
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="affectation"]/div/div/form/div[2]/div/div/div[5]/p/input'))).send_keys(Effective_Date)

            # Upload file if provided
            if file:
                file_input = self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='file']")))
                file_input.send_keys(file)
            if salaire:
                input=self.find_element(By.XPATH, '//*[@id="affectation"]/div/div/form/div[2]/div/div/div[7]/input')
                input.clear()
                input.send_keys(salaire)
            # Save
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="affectation"]/div/div/form/div[3]/div/button[2]'))).click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.handle_error_popup()
            raise e
            
    def add(self, employee='', type='', element='', ref_note='', datefin='', effective_date='', file=''):
        try:
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[1]/button'))).click()
            
            self.no_data._select_by_enter('//*[@id="affectation"]/div/div/form/div[2]/div/div/div[1]/select-employe/div/div[1]/input', employee)
            if type:
                self.no_data._select_by_enter('//*[@id="affectation"]/div/div/form/div[2]/div/div/div[2]/async-enum-select/div/div[1]/input', type)
                self.no_data._select_by_enter('//*[@id="affectation"]/div/div/form/div[2]/div/div/div[3]/select-org/div/div[1]/input', element)
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="affectation"]/div/div/form/div[2]/div/div/div[4]/input'))).send_keys(ref_note)
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="affectation"]/div/div/form/div[2]/div/div/div[5]/p/input'))).send_keys(datefin)
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="affectation"]/div/div/form/div[2]/div/div/div[6]/p/input'))).send_keys(effective_date)
            
            if file:
                file_input = self.wait.until(EC.presence_of_element_located((By.NAME, "files")))
                file_input.send_keys(file)

            self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="affectation"]/div/div/form/div[3]/div/button[2]'))).click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.handle_error_popup()
            raise e
        