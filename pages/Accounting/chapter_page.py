from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from utilities.screenshot_utils import ScreenshotUtils
from utilities.no_data_pop_message import pop_Message
from locators.locators import Locators
import time

class ChapterPage:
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


    def search_chapter(self, code="", designation=""):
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
            return False
            self.no_data.check_and_handle_popup()
        except Exception as e:
            raise e

    def add_chapter(self, code, designation):
        try:
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[1]/button'))).click()
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="chapitre"]/div/div/form/div[2]/div/div/div[1]/input'))).send_keys(code)
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="chapitre"]/div/div/form/div[2]/div/div/div[2]/input'))).send_keys(designation)
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="chapitre"]/div/div/form/div[3]/div/button[2]'))).click()
            self.no_data.close_success_popup_if_visible()
            return True
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e

    def consult_chapter(self, code):
        try:
            row = self.no_data._find_row(code)
            if not row:
                raise Exception("Chapter not found")
            row.find_element(By.CLASS_NAME, "fa-info-circle").click()
            self.picture.take_screenshot(f"{code}_consult")
            close_button = self.wait.until(EC.element_to_be_clickable((By.CLASS_NAME, 'close')))
            close_button.click()
            return True
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e

    def modify_chapter(self, code='', new_designation=''):
        try:
            row = self.no_data._find_row(code)
            if not row:
                raise Exception("Chapter not found")
            row.find_element(By.CLASS_NAME, "fa-edit").click()
            type_input = self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="chapitre"]/div/div/form/div[2]/div/div/div[1]/input')))
            type_input.clear()
            type_input.send_keys(new_designation)
            type_input = self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="chapitre"]/div/div/form/div[2]/div/div/div[2]/input')))
            type_input.clear()
            type_input.send_keys(new_designation)
            # Save
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="chapitre"]/div/div/form/div[3]/div/button[2]'))).click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e

    def delete_chapter(self, code):
        try:
            row = self.no_data._find_row(code)
            if not row:
                raise Exception("Chapter not found")
            row.find_element(By.CLASS_NAME, "fa-trash").click()
            yes_btn = self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, Locators.delete_confirm_button)))
            yes_btn.click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e 