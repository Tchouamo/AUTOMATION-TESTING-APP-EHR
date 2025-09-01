from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from utilities.screenshot_utils import ScreenshotUtils
from utilities.no_data_pop_message import pop_Message
from locators.locators import Locators
import time

class DisciplinaryNoteTypesPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Locators.attent)
        self.picture = ScreenshotUtils(driver)
        self.no_data = pop_Message(driver)

    def search(self, code='', designation=''):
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
        except Exception as e:
            self.no_data.check_and_handle_popup()
            raise e

    def add(self,code, designation,  response_time):
        try:
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[1]/button'))).click()
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="code_typeSanction"]'))).send_keys(code)
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="typeNoteDisciplinaire"]/div/div/form/div[2]/div/div/div[2]/input'))).send_keys(designation)
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="typeNoteDisciplinaire"]/div/div/form/div[2]/div/div/div[3]/input'))).send_keys( response_time)
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="typeNoteDisciplinaire"]/div/div/form/div[3]/div/button[2]'))).click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.handle_error_popup()
            raise e

    def consult(self, code):
        try:
            row = self.no_data._find_row(code)
            if not row:
                return False
            row.find_element(By.XPATH, f"//tr[.//a[text()='{code}']]//a[@title='Consult']").click()
            self.picture.take_screenshot(f"{code}_consult")
            close_button = self.wait.until(EC.element_to_be_clickable((By.CLASS_NAME, 'close')))
            close_button.click()
            return True
        except Exception as e:
            self.no_data.handle_error_popup()
            raise e
        
    def delete(self, code):
        try:
            row = self.no_data._find_row(code)
            row.find_element(By.XPATH, f"//tr[.//a[text()='{code}']]//a[@title='Delete']").click()
            yes_btn = self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/div/div[2]/div/div/div/div/div[4]/button[1]')))
            yes_btn.click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.handle_error_popup()
            raise e
        
    def modify(self, code='', designation='', response_time=''):
        try:
            row = self.no_data._find_row(code)
            row.find_element(By.XPATH, f"//tr[.//a[text()='{code}']]//a[@title='Modify']").click()
            if designation:
                type_input = self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="typeNoteDisciplinaire"]/div/div/form/div[2]/div/div/div[2]/input')))
                type_input.clear()
                type_input.send_keys(designation)
            if response_time:
                type_input = self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="typeNoteDisciplinaire"]/div/div/form/div[2]/div/div/div[3]/input')))
                type_input.clear()
                type_input.send_keys(response_time)
            # Save
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="typeNoteDisciplinaire"]/div/div/form/div[3]/div/button[2]'))).click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.handle_error_popup()
            raise e
