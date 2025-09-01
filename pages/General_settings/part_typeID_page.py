from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from utilities.screenshot_utils import ScreenshotUtils
from utilities.no_data_pop_message import pop_Message
from locators.locators import Locators
import time

class PartTypeIDPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Locators.attent)
        self.picture = ScreenshotUtils(driver)
        self.no_data = pop_Message(driver)

        # Search fields
        self.code_field = '//input[@name="code"]'
        self.designation_field = '//input[@name="intitule"]'
        self.search_button = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[3]/button'

        # Add button and modal fields
        self.add_button = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[1]/button'
        self.save_button = '//*[@id="type_piece"]/div/div/form/div[3]/div/button[2]'

    def search_part(self, code="", designation=""):
        try:
            if code:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, self.code_field)))
                input.clear()
                input.send_keys(code)
            if designation:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, self.designation_field)))
                input.clear()
                input.send_keys(designation)

            self.driver.find_element(By.XPATH, self.search_button).click()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            self.no_data.check_and_handle_popup()
            raise e

    def add_part(self, code, designation):
        try:
            self.driver.find_element(By.XPATH, self.add_button).click()
            self.wait.until(EC.presence_of_element_located((By.XPATH,'//*[@id="type_piece"]/div/div/form/div[2]/div/div/div[1]/input'))).send_keys(code)
            self.wait.until(EC.presence_of_element_located((By.NAME, 'intituleen'))).send_keys(designation)
            self.wait.until(EC.element_to_be_clickable((By.XPATH, self.save_button))).click()
            self.no_data.close_success_popup_if_visible()
            return True
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e

    def consult_part(self, code):
        try:
            row = self.no_data._find_row(code)
            if not row:
                raise Exception("Part not found")
            row.find_element(By.XPATH, "//i[contains(@class,'icon-color-info')]").click()     
            self.picture.take_screenshot(f"{code}_consult")
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="type_piece"]/div/div/form/div[3]/div/button'))).click()
            return True
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e

    def modify_part(self, code='', new_designation=''):
        try:
            row = self.no_data._find_row(code)
            if not row:
                raise Exception("Part not found")
            row.find_element(By.CSS_SELECTOR, Locators.modify_icon).click()
            if new_designation:
                input=self.wait.until(EC.presence_of_element_located((By.NAME, 'intituleen')))
                input.clear()
                input.send_keys(new_designation)
            button = self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="type_piece"]/div/div/form/div[3]/div/button[2]')))
            button.click()
            self.no_data.close_success_popup_if_visible()
            return True
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e

    def delete_part(self, code):
        try:
            row = self.no_data._find_row(code)
            if not row:
                raise Exception("Part not found")
            row.find_element(By.XPATH, "//i[contains(@class,'icon-color-delete')]").click()
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/div/div[2]/div/div/div/div/div[4]/button[1]'))).click()
            self.no_data.close_success_popup_if_visible()
            return True
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e
