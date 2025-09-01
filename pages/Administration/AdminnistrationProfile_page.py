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

class AdministratonProfile_Page:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Locators.attent)
        self.picture = ScreenshotUtils(driver)
        self.no_data = pop_Message(driver)

    def search(self, code="", type="", name=""):
        try:
            if code:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[1]/input')))
                input.clear()
                input.send_keys(code)
            if type:
                self.no_data._select_by_enter('/html/body/ui-view/div[2]/main/div/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[2]/enum-select/div/div[1]/input', type)
            if name:
                self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[3]/input')))
                input.clear()
                input.send_keys(name)
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[4]/button'))).click()
        except:
            self.no_data.check_and_handle_popup()

    def consult(self, code):
        try:
            row = self.no_data._find_row(code)
            if not row:
                self.picture.take_screenshot("Profile_not_found")
                return False
            row.find_element(By.CSS_SELECTOR, "a[title='Consult']").click()
            self.picture.take_screenshot(f"{code}_consult")
            close_button = self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/div/div/div/div/div[2]/form/div[2]/div[1]/div/button')))
            close_button.click()
        except Exception as e:
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/div/div/div/div/div[2]/form/div[2]/div[1]/div/button'))).click()
            raise e
        
    def duplicate(self, code='', new_code='', name=''):
        try:    
            row = self.no_data._find_row(code)
            if not row:
                self.picture.take_screenshot("Profile_not_found")
                return False
            row.find_element(By.CSS_SELECTOR, "a[title='Duplicate']").click()
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="pills-info"]/div[1]/div[1]/div[1]/input'))).send_keys(new_code)
            self.wait.until(EC.presence_of_element_located((By.NAME, 'en'))).send_keys(name)
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/div/div/div/div/div[2]/form/div[2]/div[2]/div/button'))).click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.handle_error_popup()
            try:
                self.driver.find_element(By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/div/div/div/div/div[2]/form/div[2]/div[1]/div/button').click()
            except:
                raise e
            
    def delete(self, code):
        try:
            row = self.no_data._find_row(code)
            if not row:
                raise Exception("Profile not found")
            row.find_element(By.CSS_SELECTOR, "a[title='Delete']").click()
            yes_button = self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/div[3]/div[2]/div/div/div/div/div[4]/button[1]')))
            yes_button.click()
            self.no_data.check_and_handle_popup()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e
            
    def add(self, code, name, type, password, MaxSession, MaxConnectionAttempt, UserNameValidity, PasswordValidity, MinPassLength, MinDigNum, MinNumSpecialCharac, MinNumCapitalLetters):
        try:
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/div/div/div/div/div[1]/button'))).click()
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="pills-info"]/div[1]/div[1]/div[1]/input'))).send_keys(code)
            self.wait.until(EC.presence_of_element_located((By.NAME, 'en'))).send_keys(name)

            self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="pills-info"]/div[1]/div[1]/div[3]/enum-select/div/div[1]'))).click()
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="pills-info"]/div[1]/div[1]/div[3]/enum-select/div/div[1]/input'))).send_keys(type, Keys.ENTER)
            
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="pills-info"]/div[1]/div[2]/div[1]/input'))).send_keys(password)
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="pills-info"]/div[1]/div[2]/div[2]/input'))).send_keys(MaxSession)
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="pills-info"]/div[1]/div[2]/div[3]/input'))).send_keys(MaxConnectionAttempt)
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="pills-info"]/div[1]/div[3]/div[1]/input'))).send_keys(UserNameValidity)
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="pills-info"]/div[1]/div[3]/div[2]/input'))).send_keys(PasswordValidity)
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="pills-info"]/div[1]/div[3]/div[3]/input'))).send_keys(MinPassLength)
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="pills-info"]/div[1]/div[4]/div[1]/input'))).send_keys(MinDigNum)
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="pills-info"]/div[1]/div[4]/div[2]/input'))).send_keys(MinNumSpecialCharac)
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="pills-info"]/div[1]/div[4]/div[3]/input'))).send_keys(MinNumCapitalLetters)

            #profile permissions
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="pills-profile-tab"]'))).click()
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="v-pills-tabContent"]/div/profile-module/div/div/div/table/thead/tr/th[3]/label/span[2]'))).click()
            
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/div/div/div/div/div[2]/form/div[2]/div[2]/div/button'))).click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.handle_error_popup()
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/div/div/div/div/div[2]/form/div[2]/div[1]/div/button'))).click()
            raise e
        
    def modify(self, code='', name='', type='', password='', MaxSession='', MaxConnectionAttempt='', UserNameValidity='', PasswordValidity='', MinPassLength='', MinDigNum='', MinNumSpecialCharac='', MinNumCapitalLetters=''):
        try:
            row = self.no_data._find_row(code)
            if not row:
                raise Exception("Profile not found")
            row.find_element(By.CSS_SELECTOR, "a[title='Modify']").click()
            if name:
                input= self.wait.until(EC.presence_of_element_located((By.NAME, 'en')))
                input.clear()
                input.send_keys(name)
            if type:
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="pills-info"]/div[1]/div[1]/div[3]/enum-select/div/div[1]'))).click()
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="pills-info"]/div[1]/div[1]/div[3]/enum-select/div/div[1]/input'))).send_keys(type, Keys.ENTER)
            if password:
                input= self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="pills-info"]/div[1]/div[2]/div[1]/input')))
                input.clear()
                input.send_keys(password)
            if MaxSession:
                input= self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="pills-info"]/div[1]/div[2]/div[1]/input')))
                input.clear()
                input.send_keys(MaxSession)
            if MaxConnectionAttempt:
                input= self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="pills-info"]/div[1]/div[2]/div[3]/input')))
                input.clear()
                input.send_keys(MaxConnectionAttempt)
            if UserNameValidity:
                input= self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="pills-info"]/div[1]/div[3]/div[1]/input')))
                input.clear()
                input.send_keys(UserNameValidity)
            if PasswordValidity:
                input= self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="pills-info"]/div[1]/div[3]/div[2]/input')))
                input.clear()
                input.send_keys(PasswordValidity)
            if MinPassLength:
                input= self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="pills-info"]/div[1]/div[3]/div[3]/input')))
                input.clear()
                input.send_keys(MinPassLength)
            if MinDigNum:
                input= self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="pills-info"]/div[1]/div[4]/div[1]/input')))
                input.clear()
                input.send_keys(MinDigNum)
            if MinNumSpecialCharac:
                input= self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="pills-info"]/div[1]/div[4]/div[2]/input')))
                input.clear()
                input.send_keys(MinNumSpecialCharac)
            if MinNumCapitalLetters:
                input= self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="pills-info"]/div[1]/div[4]/div[3]/input')))
                input.clear()
                input.send_keys(MinNumCapitalLetters)

            button = self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/div/div/div/div/div[2]/form/div[2]/div[2]/div/button')))
            button.click()
            self.no_data.close_success_popup_if_visible()
            return True
        except Exception as e:
            self.no_data.handle_error_popup()
            try:
                self.driver.find_element(By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/div/div/div/div/div[2]/form/div[2]/div[1]/div/button').click()
            except:
                raise e
