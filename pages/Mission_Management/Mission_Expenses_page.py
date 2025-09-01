from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from utilities.screenshot_utils import ScreenshotUtils
from utilities.no_data_pop_message import pop_Message
from selenium.webdriver.common.keys import Keys
from locators.locators import Locators
import time

class MissionExpensePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Locators.attent)
        self.picture = ScreenshotUtils(driver)
        self.no_data = pop_Message(driver)

    def search_expense(self, code="", designation=""):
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
            raise e

    def add_expense(self, code='', designation='', missionAllocation='Fix', amount=''):
        try:
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[1]/button'))).click()
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="code"]'))).send_keys(code)
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="fraisMission"]/div/div/form/div[2]/div/div/div[2]/input'))).send_keys(designation)
            #MISSION EXPENSE
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="fraisMission"]/div/div/form/div[2]/div/div/div[3]/async-enum-select/div/div[1]'))).click()
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="fraisMission"]/div/div/form/div[2]/div/div/div[3]/async-enum-select/div/div[1]/input'))).send_keys(missionAllocation, Keys.ENTER)
            #AMOUNT
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="fraisMission"]/div/div/form/div[2]/div/div/div[4]/input'))).send_keys(amount)
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="fraisMission"]/div/div/form/div[3]/div/button[2]'))).click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.handle_error_popup()
            raise e

    def consult_expense(self, code):
        try:
            row = self.no_data._find_row(code)
            if not row:
                return False
            row.find_element(By.XPATH, "//a[@title='Consult']").click()
            
            self.picture.take_screenshot(f"{code}_consult")
            close_button = self.wait.until(EC.element_to_be_clickable((By.CLASS_NAME, 'close')))
            close_button.click()
        except Exception as e:
            self.no_data.handle_error_popup()
            raise e

    def modify_expense(self, code='', new_designation='', amount=''):
        try:
            row = self.no_data._find_row(code)
            if not row:
                raise Exception("Expense not found")
            row.find_element(By.XPATH, "//a[@title='Modify']").click()
            if new_designation:
                input = self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="fraisMission"]/div/div/form/div[2]/div/div/div[2]/input')))
                input.clear()
                input.send_keys(new_designation)
            if amount:
                input = self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="fraisMission"]/div/div/form/div[2]/div/div/div[4]/input')))
                input.clear()
                input.send_keys(new_designation)
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="fraisMission"]/div/div/form/div[3]/div/button[2]'))).click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.handle_error_popup()
            raise e

    def delete_expense(self, code):
        try:
            row = self.no_data._find_row(code)
            if not row:
                raise Exception("Expense not found")
            row.find_element(By.XPATH, "//a[@title='Delete']").click()
            yes_btn = self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/div/div[2]/div/div/div/div/div[4]/button[1]')))
            yes_btn.click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e
