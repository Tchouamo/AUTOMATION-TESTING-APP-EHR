import os
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from utilities.screenshot_utils import ScreenshotUtils
from utilities.no_data_pop_message import pop_Message
from selenium.webdriver.common.keys import Keys
from locators.locators import Locators
from utilities.set_toggle import toggle
import time

class Languages_Page:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Locators.attent)
        self.picture = ScreenshotUtils(driver)
        self.no_data = pop_Message(driver)
        self.toggle = toggle(driver)

    def search(self, code="", name="", active=""):
        try:
            if code:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[1]/input')))
                input.clear()
                input.send_keys(code)
            if name:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[2]/input')))
                input.clear()
                input.send_keys(name)
            if active:
                self.toggle.set_check_toggle(active)
        except:
            self.no_data.check_and_handle_popup()

    def consult(self, code):
        try:
            self.action(language_code=code, action_type='consult')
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
            self.action(language_code=code, action_type='delete')
            yes_button = self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/div/div[2]/div/div/div/div/div[4]/button[1]')))
            yes_button.click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e
            
    def add(self, code, name, mode, flag, local, preferred, active):
        try:
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/div/div/div/div/div[1]/button'))).click()
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="language"]/div/div/form/div[2]/div/div[1]/div[1]/input'))).send_keys(code)
            self.wait.until(EC.presence_of_element_located((By.NAME, 'en'))).send_keys(name)
            
            dropdown = self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="language"]/div/div/form/div[2]/div/div[2]/div[1]/async-enum-select/div/div[1]/input')))
            dropdown.click()
            # Get dropdown options
            if mode == "left":
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="language"]/div/div/form/div[2]/div/div[2]/div[1]/async-enum-select/div/div[2]/div/div/div[3]/div'))).click()
            else:
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="language"]/div/div/form/div[2]/div/div[2]/div[1]/async-enum-select/div/div[2]/div/div/div[4]'))).click()

            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="language"]/div/div/form/div[2]/div/div[2]/div[2]/input'))).send_keys(flag)
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="language"]/div/div/form/div[2]/div/div[3]/div[1]/input'))).send_keys(local)
            
            if preferred=='yes':
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="language"]/div/div/form/div[2]/div/div[3]/div[2]/label[2]'))).click()
        
            if active=='yes':
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="language"]/div/div/form/div[2]/div/div[3]/div[3]/label[2]'))).click()

            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="language"]/div/div/form/div[3]/div/button[1]'))).click()
            self.wait.until(EC.element_to_be_clickable((By.CLASS_NAME, 'close'))).click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e
        
    def modify(self, code='', name='', mode='', flag='', local='', preferred='', active=''):
        try:
            self.action(language_code=code, action_type='modify')
            if name:
                input = self.wait.until(EC.presence_of_element_located((By.NAME, 'en')))
                input.clear()
                input.send_keys(name)
            if mode:
                dropdown = self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="language"]/div/div/form/div[2]/div/div[2]/div[1]/async-enum-select/div/div[1]')))
                dropdown.click()
                # Normalize value
                value = mode.strip().lower()
                # Get dropdown options
                options = self.wait.until(EC.presence_of_element_located((By.CLASS_NAME, "ui-select-choices-row")))
                if value == "left":
                    options[1].click()
                else:
                    options[2].click()
            if flag:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="language"]/div/div/form/div[2]/div/div[2]/div[2]/input')))
                input.clear()
                input.send_keys(flag)
            if local:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="language"]/div/div/form/div[2]/div/div[3]/div[1]/input')))
                input.clear()
                input.send_keys(local)
            if preferred:
                preferred_checkbox = self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "input[ng-model='vm.record.prefered']")))
                if not preferred_checkbox.is_selected():
                    preferred_checkbox.click()
        
            if active:
                active_checkbox = self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "input[ng-model='vm.record.active']")))
                if not active_checkbox.is_selected():
                    active_checkbox.click()
            button = self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="language"]/div/div/form/div[3]/div/button[1]')))
            button.click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e


    def action(self, language_code, action_type):
        try:
            if action_type.lower() == 'consult':
                xpath = f"//tr[.//a[text()='{language_code}']]//a[@title='Consult']"
            elif action_type.lower() == 'modify':
                xpath = f"//tr[.//a[text()='{language_code}']]//a[@title='Modify']"
            elif action_type.lower() == 'delete':
                xpath = f"//tr[.//a[text()='{language_code}']]//a[@title='Delete']"
            else:
                print(f"Invalid action type: {action_type}")
                return False
            # Find and click the element
            element = self.wait.until(EC.element_to_be_clickable((By.XPATH, xpath)))
            element.click()
            print(f"Clicked {action_type} for language code: {language_code}")
            return True
        except TimeoutException:
            print(f"Action '{action_type}' not found or not clickable for language code: {language_code}")
            return False
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            print(f"Error: {str(e)}")
            return False