import os
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from utilities.screenshot_utils import ScreenshotUtils
from utilities.no_data_pop_message import pop_Message
from locators.locators import Locators
import time

class LiasonAccount_Page:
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

    def search(self, code=""):
        try:
            if code:
                self.no_data._select_by_enter('/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[1]/select-reseau/div/div[1]/input', code)
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[2]/button'))).click()
            self.no_data.check_and_handle_popup()
        except Exception as e:
            raise e

    def consult(self, code):
        try:
            row = self.no_data._find_row(code)
            if not row:
                raise Exception("Liason Account not found")
            row.find_element(By.CLASS_NAME, "fa-info-circle").click()
            self.picture.take_screenshot(f"{code}_consult")
            close_button = self.wait.until(EC.element_to_be_clickable((By.CLASS_NAME, 'close')))
            close_button.click()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e

    def modify(self, code='', chapter=''):
        try:
            row = self.no_data._find_row(code)
            if not row:
                raise Exception("Liason Account not found")
            row.find_element(By.CLASS_NAME, "fa-edit").click()
            self.no_data._select_by_enter('//*[@id="liaison"]/div/div/form/div[2]/div/div[2]/div/div/div/div/table/tbody/tr[1]/td[2]/select-chapitre/div/div[1]/input', chapter)
            # Save
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="liaison"]/div/div/form/div[3]/div/button[2]'))).click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()  
            raise e


    def delete(self, code):
        try:
            row = self.no_data._find_row(code)
            if not row:
                raise Exception("Liason Account not found")
            row.find_element(By.CLASS_NAME, "fa-trash").click()
            yes_btn = self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/div/div[2]/div/div/div/div/div[4]/button[1]')))
            yes_btn.click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e