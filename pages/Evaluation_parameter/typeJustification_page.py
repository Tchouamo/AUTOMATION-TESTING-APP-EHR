import os
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.keys import Keys
from utilities.screenshot_utils import ScreenshotUtils
import time
from utilities.no_data_pop_message import pop_Message
from locators.locators import Locators

class typeJustification_Page:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Locators.attent)
        self.picture = ScreenshotUtils(driver)
        self.no_data = pop_Message(driver)


        # Add
        self.add_button = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[1]/button'
        self.save_button = '//*[@id="typeJustificatif"]/div/div/form/div[3]/div/button[2]'

        # Table rows
        self.table_rows = '//table/tbody/tr'
        self.consult_icon = './/a[@title="Consult"]'
        self.modify_icon = './/a[@title="Modify"]'
        self.delete_icon = 'td i.fa-trash'

    def search(self, code="", input_mode="", designation=""):
        try:
            if code:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[1]/input')))
                input.clear()
                input.send_keys(code)
            if input_mode:
                self._select_input_mode('/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[2]/enum-select/div/div[1]', input_mode)
            if designation:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[3]/input')))
                input.clear()
                input.send_keys(designation)
            self.wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'Search')]"))).click()
        except:
            self.no_data.check_and_handle_popup()

    def consult(self, code):
        try:
            row = self.no_data._find_row(code)
            if not row:
                self.picture.take_screenshot("grade_not_found")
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
        

    def delete(self, code):
        try:
            row = self.no_data._find_row(code)
            if not row:
                raise Exception("justificationFunction not found")
            row.find_element(By.CSS_SELECTOR, self.delete_icon).click()
            yes_button = self.wait.until(EC.element_to_be_clickable((By.XPATH, '//button[@class="btn btn-red"]')))
            yes_button.click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e


    def add_type_justification(self, code: str, designation: str, property_list: list[dict]):
        try:
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[1]/button'))).click()
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="typeJustificatif"]/div/div/form/div[2]/div/div[1]/div[1]/input'))).send_keys(code)
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="typeJustificatif"]/div/div/form/div[2]/div/div[1]/div[2]/input'))).send_keys(designation)

            # For each property in the list
            for prop in property_list:
                # Fill Property
                prop_dropdown = self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="typeJustificatif"]/div/div/form/div[2]/div/div[2]/div/div/div[2]/div[1]/div[1]/select-propriete/div/div[1]/input')))
                prop_dropdown.click()
                prop_dropdown.send_keys(prop["property_code"])
                prop_dropdown.send_keys(Keys.ENTER)

                # Mandatory (yes = 1st option, no = 2nd option)
                self.no_data._select_bool_dropdown('//*[@id="typeJustificatif"]/div/div/form/div[2]/div/div[2]/div/div/div[2]/div[1]/div[2]/bool-select/div/div[1]', prop["mandatory"])

                # Unique
                self.no_data._select_bool_dropdown('//*[@id="typeJustificatif"]/div/div/form/div[2]/div/div[2]/div/div/div[2]/div[1]/div[3]/bool-select/div/div[1]', prop["unique"])

                # Realization value
                self.no_data._select_bool_dropdown('//*[@id="typeJustificatif"]/div/div/form/div[2]/div/div[2]/div/div/div[2]/div[1]/div[4]/bool-select/div/div[1]', prop["realization_value"])

                # Afficher
                self.no_data._select_bool_dropdown('//*[@id="typeJustificatif"]/div/div/form/div[2]/div/div[2]/div/div/div[2]/div[1]/div[5]/bool-select/div/div[1]', prop["afficher"])

                # Input Mode
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="typeJustificatif"]/div/div/form/div[2]/div/div[2]/div/div/div[2]/div[1]/div[6]/async-enum-select/div/div[1]'))).click()
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="typeJustificatif"]/div/div/form/div[2]/div/div[2]/div/div/div[2]/div[1]/div[6]/async-enum-select/div/div[1]/input'))).send_keys( prop["input_mode"], Keys.ENTER)
                # Click Add button
                self.wait.until(EC.presence_of_element_located((By.XPATH, "//button[@ng-click='vm.add(vm.propriete); vm.propriete ={}']"))).click()

            # Save the form
            self.no_data.scroll_to_bottom()
            self.driver.find_element(By.XPATH, self.save_button).click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            
            
            raise e
        
    def modify_type_justification(self, code: str, new_code: str, designation: str, property_list: list[dict]):
        try:
            row = self.no_data._find_row(code)

            # Click the modify icon
            row.find_element(By.CSS_SELECTOR, Locators.modify_icon).click()

            if new_code:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="typeJustificatif"]/div/div/form/div[2]/div/div[1]/div[1]/input')))
                input.clear()
                input.send_keys(new_code)
            if designation:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="typeJustificatif"]/div/div/form/div[2]/div/div[1]/div[2]/input')))
                input.clear()
                input.send_keys(designation)

            if property_list:
                for prop in property_list:
                # Fill Property
                    try:
                        prop_dropdown = self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="typeJustificatif"]/div/div/form/div[2]/div/div[2]/div/div/div[2]/div[1]/div[1]/select-propriete/div/div[1]/input')))
                        prop_dropdown.click()
                        prop_dropdown.send_keys(prop["property_code"])
                        prop_dropdown.send_keys(Keys.ENTER)
                        self.no_data._select_bool_dropdown('//*[@id="typeJustificatif"]/div/div/form/div[2]/div/div[2]/div/div/div[2]/div[1]/div[2]/bool-select/div/div[1]', prop["mandatory"])
                        self.no_data._select_bool_dropdown('//*[@id="typeJustificatif"]/div/div/form/div[2]/div/div[2]/div/div/div[2]/div[1]/div[3]/bool-select/div/div[1]', prop["unique"])
                        self.no_data._select_bool_dropdown('//*[@id="typeJustificatif"]/div/div/form/div[2]/div/div[2]/div/div/div[2]/div[1]/div[4]/bool-select/div/div[1]', prop["realization_value"])
                        self.no_data._select_bool_dropdown('//*[@id="typeJustificatif"]/div/div/form/div[2]/div/div[2]/div/div/div[2]/div[1]/div[5]/bool-select/div/div[1]', prop["afficher"])
                        self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="typeJustificatif"]/div/div/form/div[2]/div/div[2]/div/div/div[2]/div[1]/div[6]/async-enum-select/div/div[1]'))).click()
                        self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="typeJustificatif"]/div/div/form/div[2]/div/div[2]/div/div/div[2]/div[1]/div[6]/async-enum-select/div/div[1]/input'))).send_keys( prop["input_mode"], Keys.ENTER)
                        self.wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@ng-click='vm.add(vm.propriete); vm.propriete ={}']"))).click()
                    except:
                        self.no_data.handle_error_popup()

                self.no_data.scroll_to_bottom()
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="typeJustificatif"]/div/div/form/div[3]/div/button[2]'))).click()
            self.no_data.close_success_popup_if_visible()
            return True
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e
