import os
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from utilities.screenshot_utils import ScreenshotUtils
from selenium.webdriver.common.keys import Keys
import time
from utilities.no_data_pop_message import pop_Message
from locators.locators import Locators

class properties_Page:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Locators.attent)
        self.picture = ScreenshotUtils(driver)
        self.no_data = pop_Message(driver)
        

        # Locators
        self.search_button = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[4]/button'

        # Add
        self.add_button = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[1]/button'
        self.save_button = '//*[@id="propriete"]/div/div/form/div[3]/div/button[2]'
        self.add_file = '//*[@id="contrat"]/div/div/form/div[2]/div/div/div[5]/input'

        # Table rows
        self.table_rows = '//table/tbody/tr'
        self.consult_icon = './/a[@title="Consult"]'
        self.modify_icon = './/a[@title="Modify"]'
        self.delete_icon = './/i[contains(@class, "fa-trash")]'
        self.delete_confirm_button = '//button[@class="btn btn-red"]'

    def search(self, code="", type="", designation=""):
        try:
            if code:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[1]/input')))
                input.clear()
                input.send_keys(code)
            if type:
                self.no_data._select_by_enter('/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[2]/enum-select/div/div[1]/input', type)
            if designation:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[3]/input')))
                input.clear()
                input.send_keys(designation)
            input=self.wait.until(EC.element_to_be_clickable((By.XPATH, self.search_button))).click()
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
            row.find_element(By.XPATH, './/a[@title="Consult"]').click()
            self.picture.take_screenshot(f"{code}_consult_view")
            wait = self.wait
            close_button = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, 'close')))
            close_button.click()
            return True
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e

    def modify(self, code='', designation='', size='', dataType=''):
        try:
            row = self.no_data._find_row(code)
            if not row:
                raise Exception("Contract not found")
            row.find_element(By.CSS_SELECTOR, Locators.modify_icon).click()

            if code:
                code_input = self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="propriete"]/div/div/form/div[2]/div/div/div[2]/input')))
                code_input.clear()
                code_input.send_keys(code)

            if designation:
                designation_input = self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="propriete"]/div/div/form/div[2]/div/div/div[1]/input')))
                designation_input.clear()
                designation_input.send_keys(designation)

            if size:
                size_input = self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="propriete"]/div/div/form/div[2]/div/div/div[3]/input')))
                size_input.clear()
                size_input.send_keys(size)

            if dataType:
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="propriete"]/div/div/form/div[2]/div/div/div[4]/async-enum-select/div/div[1]'))).click()
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="propriete"]/div/div/form/div[2]/div/div/div[4]/async-enum-select/div/div[1]/input'))).send_keys(dataType, Keys.ENTER)
            # Save
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="propriete"]/div/div/form/div[3]/div/button[2]'))).click()
            self.no_data.close_success_popup_if_visible()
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
            yes_btn = self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/div/div[2]/div/div/div/div/div[4]/button[1]')))
            yes_btn.click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e

    def add(self, code, designation, size, dataType):
        try:
            self.no_data.scroll_to_top()
            self.wait.until(EC.presence_of_element_located((By.XPATH, self.add_button))).click()
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="propriete"]/div/div/form/div[2]/div/div/div[1]/input'))).send_keys(designation)
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="propriete"]/div/div/form/div[2]/div/div/div[2]/input'))).send_keys(code)
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="propriete"]/div/div/form/div[2]/div/div/div[3]/input'))).send_keys(size)
            self.no_data._select_by_enter('//*[@id="propriete"]/div/div/form/div[2]/div/div/div[4]/async-enum-select/div/div[1]/input', dataType)
            self.wait.until(EC.presence_of_element_located((By.XPATH, self.save_button))).click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e
            
