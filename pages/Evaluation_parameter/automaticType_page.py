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

class automaticType_Page:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Locators.attent)
        self.picture = ScreenshotUtils(driver)
        self.no_data = pop_Message(driver)

        # Locators
        self.search_button = '//button[contains(@class, "rc-btn-search")]'
        self.no_data_alert = '//div[contains(text(),"No data available")]'
        self.alert_ok_button = '//button//span[contains(text(),"OK")]'

        # Add
        self.add_button = '//button[contains(@class,"rc-btn-add")]'
        self.save_button = '//button[contains(@class,"rc-btn-save")]'

        # Table rows
        self.table_rows = '//table/tbody/tr'
        self.consult_icon = './/a[@title="Consult"]'
        self.modify_icon = './/a[@title="Modify"]'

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

            self.wait.until(EC.element_to_be_clickable((By.XPATH, self.search_button))).click()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            raise e

    def consult(self, code):
        try:
            row = self.no_data._find_row(code)
            if not row:
                return False
            row.find_element(By.CSS_SELECTOR, Locators.consult_icon).click()
            self.picture.take_screenshot(f"{code}_consult")
            close_button = self.wait.until(EC.element_to_be_clickable((By.CLASS_NAME, 'close')))
            close_button.click()
            return True
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e

    def modify(self, code='', Type='', dataSource=''):
        try:
            row = self.no_data._find_row(code)
            row.find_element(By.CSS_SELECTOR, Locators.modify_icon).click()

            if Type:
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="typeJustificatif"]/div/div/form/div[2]/div/div[2]/div/div[1]/div[1]/async-enum-select/div/div[1]'))).click()
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="typeJustificatif"]/div/div/form/div[2]/div/div[2]/div/div[1]/div[2]/select-extraction/div/div[1]'))).send_keys(Type, Keys.ENTER)
            if dataSource:
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="typeJustificatif"]/div/div/form/div[2]/div/div[2]/div/div[1]/div[2]/select-extraction/div/div[1]'))).click()
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="typeJustificatif"]/div/div/form/div[2]/div/div[2]/div/div[1]/div[2]/select-extraction/div/div[1]/input'))).send_keys(dataSource, Keys.ENTER)
            
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="typeJustificatif"]/div/div/form/div[3]/div/button[2]'))).click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e


    def add(self, Type, dataSource):
        try:
            add_btn = self.wait.until(EC.presence_of_element_located((By.XPATH, self.add_button)))
            add_btn.click()
            self.no_data._select_by_enter( '//*[@id="typeJustificatif"]/div/div/form/div[2]/div/div[2]/div/div[1]/div[1]/async-enum-select/div/div[1]/input', Type)
            self.no_data._select_by_enter('//*[@id="typeJustificatif"]/div/div/form/div[2]/div/div[2]/div/div[1]/div[2]/select-extraction/div/div[1]/input', dataSource)
            save_btn = self.wait.until(EC.element_to_be_clickable((By.XPATH, self.save_button)))
            save_btn.click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e

        
        
    