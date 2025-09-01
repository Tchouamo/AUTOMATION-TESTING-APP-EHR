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

class LoggingTopics_Page:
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
                input.clear()
                input.send_keys(code)
            if designation:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[2]/input')))
                input.clear()
                input.send_keys(designation)
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[3]/button'))).click()
            self.no_data.check_and_handle_popup()
        except Exception as e:
            raise e

    def consult(self, code):
        try:
            row = self.no_data._find_row(code)
            if not row:
                raise Exception("Logging not found")
            row.find_element(By.CLASS_NAME, "fa-info-circle").click()
            self.picture.take_screenshot(f"{code}_consult")
            close_button = self.wait.until(EC.element_to_be_clickable((By.CLASS_NAME, 'close')))
            close_button.click()
            return True
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e

    def modify(self, code='', designation='', denominateur='', numerateur='', sens='', typeCompt=''):
        try:
            row = self.no_data._find_row(code)
            if not row:
                raise Exception("Logging not found")
            row.find_element(By.CSS_SELECTOR, self.modify_icon).click()
            if code:
                code_input = self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="rubJournalPaie"]/div/div/form/div[2]/div/div[1]/div[1]/input')))
                code_input.clear()
                code_input.send_keys(code)

            if designation:
                designation_input =self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="rubJournalPaie"]/div/div/form/div[2]/div/div[1]/div[2]/input')))
                designation_input.clear()
                designation_input.send_keys(designation)

            if denominateur:
                denominateur_input = self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="rubJournalPaie"]/div/div/form/div[2]/div/div[2]/div[1]/input')))
                denominateur_input.clear()
                denominateur_input.send_keys(denominateur)

            if numerateur:
                numerateur_input = self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="rubJournalPaie"]/div/div/form/div[2]/div/div[2]/div[2]/input')))
                numerateur_input.clear()
                numerateur_input.send_keys(numerateur)

            # Modify start date if provided
            if sens:
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="rubJournalPaie"]/div/div/form/div[2]/div/div[3]/div[1]/select'))).click()
                if sens=='c':
                    self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="rubJournalPaie"]/div/div/form/div[2]/div/div[3]/div[1]/select/option[1]'))).click()
                else:
                    self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="rubJournalPaie"]/div/div/form/div[2]/div/div[3]/div[1]/select/option[2]'))).click()
            # Modify end date if provided
            if typeCompt:
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="rubJournalPaie"]/div/div/form/div[2]/div/div[3]/div[2]/select-type-compte-employe/div/div[1]/div'))).click()
                self.no_data._select_by_enter_one_text('//*[@id="rubJournalPaie"]/div/div/form/div[2]/div/div[3]/div[2]/select-type-compte-employe/div/div[1]/input', typeCompt)    
            # Save
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="rubJournalPaie"]/div/div/form/div[3]/div/button[2]'))).click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e


    def delete(self, code):
        try:
            row = self.no_data._find_row(code)
            if not row:
                raise Exception("Logging not found")
            row.find_element(By.CSS_SELECTOR, self.delete_icon).click()
            yes_btn = self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/div/div[2]/div/div/div/div/div[4]/button[1]')))
            yes_btn.click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e

    def add(self, code, designation, denominateur, numerateur, sens, typeCompt):
        try:
            add_btn = self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[1]/button')))
            add_btn.click()
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="rubJournalPaie"]/div/div/form/div[2]/div/div[1]/div[1]/input'))).send_keys(code)
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="rubJournalPaie"]/div/div/form/div[2]/div/div[1]/div[2]/input'))).send_keys(designation)
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="rubJournalPaie"]/div/div/form/div[2]/div/div[2]/div[1]/input'))).send_keys(denominateur)
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="rubJournalPaie"]/div/div/form/div[2]/div/div[2]/div[2]/input'))).send_keys(numerateur)
            self._select_input_mode('//*[@id="rubJournalPaie"]/div/div/form/div[2]/div/div[3]/div[1]/select', sens)
            self.no_data._select_by_enter('//*[@id="rubJournalPaie"]/div/div/form/div[2]/div/div[3]/div[2]/select-type-compte-employe/div/div[1]/input', typeCompt)
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="rubJournalPaie"]/div/div/form/div[3]/div/button[2]'))).click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e

    def _select_input_mode(self, path_attr, value: str):
        dropdown = self.wait.until(EC.presence_of_element_located((By.XPATH, path_attr)))
        dropdown.click()
        dropdown.send_keys(value)
        dropdown.send_keys(Keys.ENTER)