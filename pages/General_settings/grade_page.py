from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from utilities.screenshot_utils import ScreenshotUtils
from utilities.no_data_pop_message import pop_Message
from locators.locators import Locators
import time

class GradePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Locators.attent)
        self.picture = ScreenshotUtils(driver)
        self.no_data = pop_Message(driver)

        # Search Fields
        self.code_field = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[1]/input'
        self.rang_field = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[2]/input'
        self.designation_field = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[3]/input'
        self.search_button = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[4]/button'

        # Add Fields
        self.add_button = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[1]/button'

    def search_grade(self, code='', designation='', rang=''):
        try:
            if code:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, self.code_field)))
                input.clear()
                input.send_keys(code)
            if designation:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, self.designation_field)))
                input.clear()
                input.send_keys(designation)
            if rang:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, self.rang_field)))
                input.clear()
                input.send_keys(rang)

            self.wait.until(EC.element_to_be_clickable((By.XPATH, self.search_button))).click()
            return False
        except Exception as e:
            self.no_data.check_and_handle_popup()
            raise e

    def add_grade(self, code, designation, rang):
        try:
            self.wait.until(EC.element_to_be_clickable((By.XPATH, self.add_button))).click()
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="grade"]/div/div/form/div[2]/div/div/div[1]/input'))).send_keys(code)
            self.driver.find_element(By.NAME, 'intituleen').send_keys(designation)
            self.driver.find_element(By.XPATH, '//*[@id="grade"]/div/div/form/div[2]/div/div/div[3]/input').send_keys(rang)
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="grade"]/div/div/form/div[3]/div/button[2]'))).click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e

    def consult_grade(self, code):
        try:
            row = self.no_data._find_row(code)
            if not row:
                self.picture.take_screenshot("grade_not_found")
                return False
            row.find_element(By.CSS_SELECTOR, Locators.consult_icon).click()
            self.picture.take_screenshot(f"{code}_consult")
            wait = WebDriverWait(self.driver, Locators.attent)
            close_button = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, 'close')))
            close_button.click()
            return True
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            self.picture.take_screenshot("consult_grade_error")
            raise e

    def modify_grade(self, code='', new_designation='', rang=''):
        try:
            row = self.no_data._find_row(code)
            if not row:
                raise Exception("Grade not found")
            row.find_element(By.CSS_SELECTOR, Locators.modify_icon).click()
            if new_designation:
                designation_input = self.wait.until(EC.presence_of_element_located((By.NAME, 'intituleen')))
                designation_input.clear()
                designation_input.send_keys(new_designation)
            if rang:
                rang_input = self.driver.find_element(By.XPATH, '//*[@id="grade"]/div/div/form/div[2]/div/div/div[3]/input')
                rang_input.clear()
                rang_input.send_keys(rang)
            button = self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="grade"]/div/div/form/div[3]/div/button[2]')))
            button.click()
            self.no_data.close_success_popup_if_visible()
            return True
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e

    def delete_grade(self, code):
        try:
            row = self.no_data._find_row(code)
            if not row:
                raise Exception("Grade not found")
            row.find_element(By.CSS_SELECTOR, Locators.delete_icon).click()
            yes_button = self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/div/div[2]/div/div/div/div/div[4]/button[1]')))
            yes_button.click()
            self.no_data.close_success_popup_if_visible()
            return True
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e
