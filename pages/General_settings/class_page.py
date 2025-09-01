from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from utilities.screenshot_utils import ScreenshotUtils
from utilities.no_data_pop_message import pop_Message
from locators.locators import Locators
from utilities.set_toggle import toggle
import time

class Class_pagePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Locators.attent)
        self.picture = ScreenshotUtils(driver)
        self.no_data = pop_Message(driver)
        self.no_data = pop_Message(driver)
        self.toggle = toggle(driver)

        # Locators
        self.search_button = '//button[contains(@class, "rc-btn-search")]'

        # Add
        self.add_button = '//button[contains(@class,"rc-btn-add")]'
        self.save_button = "//button[normalize-space(text())='Save']"

        # Table rows
        self.delete_confirm_button = '/html/body/div/div[2]/div/div/div/div/div[4]/button[1]'

    def search(self, code="", groupe_code="", echelon="", gross_sal="", gross_sal_max=""):
        try:
            if code:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[1]/input')))
                input.clear()
                input.send_keys(code)
            if groupe_code:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[2]/input')))
                input.clear()
                input.send_keys(groupe_code)
            if echelon:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[3]/input')))
                input.clear()
                input.send_keys(echelon)
            if gross_sal:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[4]/input')))
                input.clear()
                input.send_keys(gross_sal)
            if gross_sal_max:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[5]/input')))
                input.clear()
                input.send_keys(gross_sal_max)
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
            wait = WebDriverWait(self.driver, Locators.attent)
            close_button = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, 'close')))
            close_button.click()
            return True
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            self.picture.take_screenshot("consult_error")
            raise e

    def modify(self, code="", groupe_code="", echelon="", currency="", gross_sal="", enable_max_salary="", gross_sal_max=""):
        try:
            row = self.no_data._find_row(code)
            if not row:
                raise Exception("Class not found")
            row.find_element(By.CSS_SELECTOR, Locators.modify_icon).click()
            wait = self.wait
            # Code
            if code:
                code_input = wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="classe"]/div/div/form/div[2]/div/div[1]/div[1]/input')))
                code_input.clear()
                code_input.send_keys(code)

            # Code Groupe
            if groupe_code:
                groupe_input = self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="classe"]/div/div/form/div[2]/div/div[1]/div[2]/input')))
                groupe_input.clear()
                groupe_input.send_keys(groupe_code)

            # Echelon
            if echelon:
                echelon_input = self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="classe"]/div/div/form/div[2]/div/div[1]/div[3]/input')))
                echelon_input.clear()
                echelon_input.send_keys(echelon)

            # Currency (Devise)
            if currency:
                self.select_currency(currency)

            # Base Salary (Salaire de base)
            if gross_sal:
                base_salary_input = self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="classe"]/div/div/form/div[2]/div/div[2]/div[2]/input')))
                base_salary_input.clear()
                base_salary_input.send_keys(gross_sal)

            # Enable "Set max salary" toggle if required
            if enable_max_salary:
                self.toggle.set_toggle_state(enable_max_salary)

            # Max Salary (SALAIREBASEMAX)
            if gross_sal_max:
                max_salary_input = self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="classe"]/div/div/form/div[2]/div/div[2]/div[4]/input')))
                max_salary_input.clear()
                max_salary_input.send_keys(gross_sal_max)

            # Save
            self.wait.until(EC.presence_of_element_located((By.XPATH, self.save_button))).click()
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
            yes_btn = self.wait.until(EC.presence_of_element_located((By.XPATH, self.delete_confirm_button)))
            yes_btn.click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e

            
    def add(self, code, groupe_code, echelon, currency, base_salary, has_max_salary, max_salary=""):
        try:
            self.wait.until(EC.element_to_be_clickable((By.XPATH, self.add_button))).click()

            # Fill Code
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="classe"]/div/div/form/div[2]/div/div[1]/div[1]/input'))).send_keys(code)

            # Fill Group Code
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="classe"]/div/div/form/div[2]/div/div[1]/div[2]/input'))).send_keys(groupe_code)

            # Fill Echelon
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="classe"]/div/div/form/div[2]/div/div[1]/div[3]/input'))).send_keys(echelon)

            # Select Currency (Devise)
            self.select_currency(currency)
            # Fill Base Salary
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="classe"]/div/div/form/div[2]/div/div[2]/div[2]/input'))).send_keys(base_salary)

            self.toggle.set_toggle_state(has_max_salary)

            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="classe"]/div/div/form/div[2]/div/div[2]/div[4]/input'))).send_keys(max_salary)
            # Save
            self.wait.until(EC.element_to_be_clickable((By.XPATH, self.save_button))).click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e

    def select_currency(self, currency):
        wait = self.wait

        # 1. Tenter de cliquer sur le bouton toggle via JS si pas cliquable
        try:
            toggle = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "select-devise .ui-select-toggle")))
            self.driver.execute_script("arguments[0].click();", toggle)
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            print("Toggle not interactable:", e)
            return False

        # 2. Attendre l’input et taper la devise
        try:
            search_input = wait.until(EC.visibility_of_element_located(
                (By.CSS_SELECTOR, "select-devise input.ui-select-search")
            ))
            search_input.clear()
            search_input.send_keys(currency)
            time.sleep(0.1)  # attendre l'apparition des options

            # 3. Appuyer sur ENTER pour sélectionner la première
            search_input.send_keys(Keys.ENTER)
            return True

        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            print("Search input error:", e)
            return False
