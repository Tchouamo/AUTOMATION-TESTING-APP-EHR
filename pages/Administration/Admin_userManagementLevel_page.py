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

class AdministrationUserManagementLevel_Page:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Locators.attent)
        self.picture = ScreenshotUtils(driver)
        self.no_data = pop_Message(driver)

    def search(self, code="", label=""):
        try:
            if code:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[1]/input')))
                input.clear()
                input.send_keys(code)
            if label:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[2]/input')))
                input.clear()
                input.send_keys(label)
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[3]/button'))).click()
        except:
            self.no_data.check_and_handle_popup()

    def consult(self, code):
        try:
            row = self.no_data._find_row(code)
            if not row:
                self.picture.take_screenshot("Level_not_found")
                return False
            row.find_element(By.CSS_SELECTOR, "a[title='Consult']").click()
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
            if not row:
                raise Exception("Level not found")
            row.find_element(By.CSS_SELECTOR, "a[title='Delete']").click()
            yes_button = self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/div/div[2]/div/div/div/div/div[4]/button[1]')))
            yes_button.click()
            self.no_data.close_success_popup_if_visible()
            return True
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e
            
    def add(self, code, level, name, field1, field2, field3, field4):
        try:
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[1]/button'))).click()
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="level"]/div/div/form/div[2]/div/div[1]/div[1]/input'))).send_keys(code)
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="level"]/div/div/form/div[2]/div/div[1]/div[2]/input'))).send_keys(level)
            self.wait.until(EC.presence_of_element_located((By.NAME, 'en'))).send_keys(name)
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="level"]/div/div/form/div[2]/div/div[2]/div[1]/input'))).send_keys(field1)    
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="level"]/div/div/form/div[2]/div/div[2]/div[2]/input'))).send_keys(field2)
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="level"]/div/div/form/div[2]/div/div[2]/div[3]/input'))).send_keys(field3)
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="level"]/div/div/form/div[2]/div/div[2]/div[4]/input'))).send_keys(field4)
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="level"]/div/div/form/div[3]/div/button[2]'))).click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            
            raise e
        
    def modify(self, code='', name='', field1='', field2='', field3='', field4=''):
        try:
            row = self.no_data._find_row(code)
            if not row:
                raise Exception("Profile not found")
            row.find_element(By.CSS_SELECTOR, "a[title='Modify']").click()
            if name:
                input= self.wait.until(EC.presence_of_element_located((By.NAME, 'en')))
                input.clear()
                input.send_keys(name)
            if field1:
                input= self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="level"]/div/div/form/div[2]/div/div[2]/div[1]/input')))
                input.clear()
                input.send_keys(field1)
            if field2:
                input= self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="level"]/div/div/form/div[2]/div/div[2]/div[2]/input')))
                input.clear()
                input.send_keys(field2)
            if field3:
                input= self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="level"]/div/div/form/div[2]/div/div[2]/div[3]/input')))
                input.clear()
                input.send_keys(field3)
            if field4:
                input= self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="level"]/div/div/form/div[2]/div/div[2]/div[4]/input')))
                input.clear()
                input.send_keys(field4)
            wait = WebDriverWait(self.driver, Locators.attent)
            button = wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="level"]/div/div/form/div[3]/div/button[2]')))
            button.click()
            self.no_data.close_success_popup_if_visible()
            return True
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e
