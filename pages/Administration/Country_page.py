import os
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from utilities.screenshot_utils import ScreenshotUtils
from utilities.no_data_pop_message import pop_Message
from locators.locators import Locators
import time

class CountryPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Locators.attent)
        self.picture = ScreenshotUtils(driver)
        self.no_data = pop_Message(driver)
        self.no_data = pop_Message(driver)


    def search(self, code="", designation=""):
        try:
            if code:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[1]/input')))
                input.clear()
                input.send_keys(code)
            if designation:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[2]/input')))
                input.clear()
                input.send_keys(designation)
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[3]/button'))).click()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            self.no_data.check_and_handle_popup()
            raise e

    def consult(self, Iso2_country_code):
        try:
            row = self.no_data._find_row(Iso2_country_code)
            if not row:
                return False
            row.find_element(By.CSS_SELECTOR, Locators.consult_icon).click()
            self.picture.take_screenshot(f"{Iso2_country_code}_consult")
            close_button = self.wait.until(EC.element_to_be_clickable((By.CLASS_NAME, 'close')))
            close_button.click()
            return True
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e
        
    def delete(self, Iso2_country_code):
        try:
            row = self.no_data._find_row(Iso2_country_code)
            if not row:
                raise Exception("Expense not found")
            row.find_element(By.CSS_SELECTOR, "a[ng-click*='deleteResource']").click()
            yes_btn = self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/div/div[2]/div/div/div/div/div[4]/button[1]')))
            yes_btn.click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e


    def modify(self, Iso2_country_code='', name='', ISO3_country_code='', numericCode='', CallSign=''):
        try:
            row = self.no_data._find_row(Iso2_country_code)
            if not row:
                raise Exception("Function found")
            row.find_element(By.CLASS_NAME, "fa-edit").click()

            if name:
                input = self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="pays"]/div/div/form/div[2]/div/div/div[2]/input')))
                input.clear()
                input.send_keys(name)
            if ISO3_country_code:
                input = self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="pays"]/div/div/form/div[2]/div/div/div[3]/input')))
                input.clear()
                input.send_keys(ISO3_country_code)
            if numericCode:
                input = self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="pays"]/div/div/form/div[2]/div/div/div[4]/input')))
                input.clear()
                input.send_keys(numericCode)
            if CallSign:
                input = self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="pays"]/div/div/form/div[2]/div/div/div[5]/input')))
                input.clear()
                input.send_keys(CallSign)

            # Save
            save_button = self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="pays"]/div/div/form/div[3]/div/button[2]')))
            save_button.click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e
            
    def add(self, ISO2_country_code='', name='', ISO3_country_code='', numericCode='', CallSign=''):
        try:
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[1]/button'))).click()
            self.wait.until(EC.presence_of_element_located((By.XPATH,'//*[@id="pays"]/div/div/form/div[2]/div/div/div[1]/input'))).send_keys(ISO2_country_code)
            if name:
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="pays"]/div/div/form/div[2]/div/div/div[2]/input'))).send_keys(name)
            if ISO3_country_code:
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="pays"]/div/div/form/div[2]/div/div/div[3]/input'))).send_keys(ISO3_country_code)
            if numericCode:
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="pays"]/div/div/form/div[2]/div/div/div[4]/input'))).send_keys(numericCode)
            if CallSign:
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="pays"]/div/div/form/div[2]/div/div/div[5]/input'))).send_keys(CallSign)
            wait = WebDriverWait(self.driver, Locators.attent)
            save_button = wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="pays"]/div/div/form/div[3]/div/button[2]')))
            save_button.click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e
            
            