from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from utilities.screenshot_utils import ScreenshotUtils
from locators.locators import Locators
from utilities.no_data_pop_message import pop_Message
import time


class TrainingLevelPage:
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
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, "/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[2]/input")))
                input.clear()
                input.send_keys(designation)
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[3]/button'))).click()
            return False
        except Exception as e:
            self.no_data.check_and_handle_popup()
            raise e

    def add(self, designation):
        try:
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[1]/button'))).click()
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="levelFormation"]/div/div/form/div[2]/div/div/div/input'))).send_keys(designation)
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="levelFormation"]/div/div/form/div[3]/div/button[2]'))).click()
            self.no_data.close_success_popup_if_visible()
            return True
        except Exception as e:
            self.no_data.handle_error_popup()
            raise e

    def consult(self, code):
        try:
            row = self.no_data._find_row(code)
            if not row:
                self.picture.take_screenshot("Training_Level_not_found")
                return False
            row.find_element(By.XPATH, f"//tr[td[a[text()='{code}']]]//a[@title='Consult']").click()
            self.picture.take_screenshot(f"{code}_consult")
            close_button = self.wait.until(EC.element_to_be_clickable((By.CLASS_NAME, 'close')))
            close_button.click()
            return True
        except Exception as e:
            self.no_data.handle_error_popup()
            raise e

    def modify(self, code='', new_designation=''):
        try:
            row = self.no_data._find_row(code)
            if not row:
                raise Exception("Training_Level not found")
            row.find_element(By.XPATH, f"//tr[td[a[text()='{code}']]]//a[@title='Modify']").click()
            if new_designation:
                designation_input = self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="levelFormation"]/div/div/form/div[2]/div/div/div/input')))
                designation_input.clear()
                designation_input.send_keys(new_designation)
            button = self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="levelFormation"]/div/div/form/div[3]/div/button[2]')))
            button.click()
            self.no_data.close_success_popup_if_visible()
            return True
        except Exception as e:
            self.no_data.handle_error_popup()
            raise e

    def delete(self, code):
        try:
            row = self.no_data._find_row(code)
            if not row:
                raise Exception("Training_Level not found")
            row.find_element(By.XPATH, f"//tr[td[a[text()='{code}']]]//a[@title='Delete']").click()
            yes_button = self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/div/div[2]/div/div/div/div/div[4]/button[1]')))
            yes_button.click()
            self.no_data.close_success_popup_if_visible()
            return True
        except Exception as e:
            self.no_data.handle_error_popup()
            raise e
