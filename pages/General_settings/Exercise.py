from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utilities.screenshot_utils import ScreenshotUtils
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.action_chains import ActionChains
from utilities.no_data_pop_message import pop_Message
from locators.locators import Locators 
import time


class ExercisePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Locators.attent)
        self.picture = ScreenshotUtils(driver)
        self.no_data = pop_Message(driver)
        # Add
        self.add_button = '//button[contains(@class,"rc-btn-add")]'
        self.save_button = '//button[contains(@class,"rc-btn-save")]'


    def search_exercise(self, year="", state="", designation=""):
        try:
            if year:
                year_input = self.driver.find_element(By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[1]/input')
                year_input.clear()
                year_input.send_keys(year)

            if state:
                state_input = self.wait.until(EC.presence_of_element_located((By.XPATH, "//input[@aria-label='State']")))
                state_input.click()
                state_input.send_keys(state[0])
                state_input.send_keys(Keys.ENTER)

            if designation:
                desig_input = self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[3]/input')))
                desig_input.clear()
                desig_input.send_keys(designation)

            self.wait.until(EC.element_to_be_clickable((By.XPATH, "/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[4]/button"))).click()
        except:
            self.no_data.check_and_handle_popup()
        

    def add_exercise(self, year, designation, start_date, end_date):
        try:
            self.wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'Add')]"))).click()

            year_input = self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="exercice"]/div/div/form/div[2]/div/div/div[1]/input')))
            year_input.send_keys(year)

            desig_input = self.wait.until(EC.presence_of_element_located((By.NAME, "libelle")))
            desig_input.send_keys(designation)
            self.wait.until(EC.presence_of_element_located((By.XPATH, "//input[@ng-model='vm.record.debut']"))).send_keys(start_date)
            self.wait.until(EC.presence_of_element_located((By.XPATH, "//input[@ng-model='vm.record.fin']"))).send_keys(end_date)
            save_button = self.wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'Save')]")))
            save_button.click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.handle_error_popup() 
            raise e

    def modify_exercise(self, year='', new_designation='', start_date='', end_date=''):
        try:
            row = self.no_data._find_row(year)
            if not row:
                raise Exception("Exercise not found")
            row.find_element(By.CSS_SELECTOR, Locators.modify_icon).click() 
            if new_designation:
                desig_input = self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="exercice"]/div/div/form/div[2]/div/div/div[2]/input')))
                desig_input.clear()
                desig_input.send_keys(new_designation)
            if start_date:
                start_field = self.wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@ng-model='vm.record.debut']")))
                start_field.clear()
                start_field.send_keys(start_date)
            if end_date:
                end_field = self.wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@ng-model='vm.record.fin']")))
                end_field.clear()
                end_field.send_keys(end_date)

            button = self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="exercice"]/div/div/form/div[3]/div/button[2]')))
            button.click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.handle_error_popup()        
            raise e

    def delete_exercise(self, year):
        try:
            self.no_data.scroll_to_top()
            row = self.no_data._find_row(year)
            if not row:
                raise Exception("Expense not found")
            row.find_element(By.CSS_SELECTOR, Locators.delete_icon).click()
            yes_btn = self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/div/div[2]/div/div/div/div/div[4]/button[1]')))
            yes_btn.click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e

    def start_exercise(self, year):
        try:
            row = self.no_data._find_row(year)
            if not row:
                raise Exception("Exercise not found")

            start_btn = row.find_element(By.XPATH, ".//a[@title='Demarrer']")
            start_btn.click()
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/div/div[2]/div/div/div/div/div[4]/button[1]'))).click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e

    def stop_exercise(self, year):
        try:
            row = self.no_data._find_row(year)
            if not row:
                raise Exception("Exercise not found")

            stop_btn = row.find_element(By.XPATH, ".//a[@title='Arreter']")
            stop_btn.click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            
            
            raise e

    def close_exercise(self, year):
        try:
            row = self.no_data._find_row(year)
            if not row:
                raise Exception("Exercise not found")
            close_btn = row.find_element(By.XPATH, ".//a[@title='Cloturer']")
            close_btn.click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e


    def consult_exercise(self, code):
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
            self.no_data.handle_error_popup()
            raise e