import os
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from utilities.screenshot_utils import ScreenshotUtils
from utilities.no_data_pop_message import pop_Message
from selenium.webdriver.common.keys import Keys
from locators.locators import Locators
import time

class AdministrationUser_User_Page:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Locators.attent)
        self.picture = ScreenshotUtils(driver)
        self.no_data = pop_Message(driver)

    def search(self, name="", UserName="", email="", status="", type="", profileType=""):
        try:
            if name:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/div/div/div/div/div[2]/div/div[1]/fieldset/form/div[1]/div[1]/input')))
                input.clear()
                input.send_keys(name)
            if UserName:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/div/div/div/div/div[2]/div/div[1]/fieldset/form/div[1]/div[2]/input')))
                input.clear()
                input.send_keys(UserName)
            if email:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/div/div/div/div/div[2]/div/div[1]/fieldset/form/div[1]/div[3]/input')))
                input.clear()
                input.send_keys(email)
            if status:
                self.no_data._select_by_enter('/html/body/ui-view/div[2]/main/div/ui-view/div/div/div/div/div[2]/div/div[1]/fieldset/form/div[2]/div[1]/enum-select/div/div[1]/input', status)
            if type:
                self.no_data._select_by_enter('/html/body/ui-view/div[2]/main/div/ui-view/div/div/div/div/div[2]/div/div[1]/fieldset/form/div[2]/div[2]/enum-select/div/div[1]/input', type)
            if profileType:
                self.no_data._select_by_enter('/html/body/ui-view/div[2]/main/div/ui-view/div/div/div/div/div[2]/div/div[1]/fieldset/form/div[2]/div[3]/enum-select/div/div[1]/input', profileType)   
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/div/div/div/div/div[2]/div/div[1]/fieldset/form/div[2]/div[4]/button'))).click()
        except:
            self.no_data.check_and_handle_popup()

            
    def add(self, UserName, name, email, type, profile, languaage, level):
        try:
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/div/div/div/div/div[1]/button'))).click()
            self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/div/div/div/div/div[2]/form/div[1]/div[1]/div[1]/div/input'))).send_keys(UserName)
            self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/div/div/div/div/div[2]/form/div[1]/div[1]/div[2]/input'))).send_keys(name)
            self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/div/div/div/div/div[2]/form/div[1]/div[1]/div[3]/div/div/input'))).send_keys(email)
            self.no_data._select_by_enter('/html/body/ui-view/div[2]/main/div/ui-view/div/div/div/div/div[2]/form/div[1]/div[2]/div[1]/enum-select/div/div[1]/input', type)
            self.no_data._select_by_enter('/html/body/ui-view/div[2]/main/div/ui-view/div/div/div/div/div[2]/form/div[1]/div[2]/div[3]/select-profile/div/div[1]/input', profile)
            self.no_data._select_by_enter('/html/body/ui-view/div[2]/main/div/ui-view/div/div/div/div/div[2]/form/div[1]/div[2]/div[4]/select-language/div/div[1]/input', languaage)
            self.no_data._select_by_enter('/html/body/ui-view/div[2]/main/div/ui-view/div/div/div/div/div[2]/form/div[1]/div[2]/div[5]/select-level/div/div[1]/input', level)
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/div/div/div/div/div[2]/form/div[2]/div/button[2]'))).click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            try:
                self.wait.until(EC.element_to_be_clickable((By.XPATH, "/html/body/div[2]/div[2]/div/div/div/div/div[4]/button"))).click()
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/div/div/div/div/div[2]/form/div[2]/div/button[1]'))).click()
            except:
                raise e
        
    def _find_user_row(self, username):
        try:
            # Wait for table to load
            table = self.wait.until(EC.presence_of_element_located((By.CLASS_NAME, "table")))
            
            # More specific XPath to find the username link in the correct column
            user_link = self.wait.until(
                EC.presence_of_element_located((
                    By.XPATH, 
                    f"//td[position()=2]//a[normalize-space()='{username}']"
                ))
            )
            
            # Return the parent row
            return user_link.find_element(By.XPATH, "./ancestor::tr")
        except (NoSuchElementException, TimeoutException):
            raise Exception(f"User with username '{username}' not found")

    def select_user_checkbox(self, username):
        if isinstance(username, str):
            username = [username]  # Convert single username to list for consistency
        
        for user in username:
            user_row = self._find_user_row(user)
            checkbox = user_row.find_element(By.CSS_SELECTOR, "input[type='checkbox']")
            
            # Scroll into view if needed
            self.driver.execute_script("arguments[0].scrollIntoView(true);", checkbox)
            
            # Wait for checkbox to be clickable
            self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "input[type='checkbox']")))
            
            if not checkbox.is_selected():
                checkbox.click()
                
                # Verify it was selected
                self.wait.until(lambda d: checkbox.is_selected())
        return True

    def deselect_user_checkbox(self, username):
        if isinstance(username, str):
            username = [username]  # Convert single username to list for consistency
        
        for user in username:
            user_row = self._find_user_row(user)
            checkbox = user_row.find_element(By.CSS_SELECTOR, "input[type='checkbox']")
            
            # Scroll into view if needed
            self.driver.execute_script("arguments[0].scrollIntoView(true);", checkbox)
            
            # Wait for checkbox to be clickable
            self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "input[type='checkbox']")))
            
            if checkbox.is_selected():
                checkbox.click()
                
                # Verify it was deselected
                self.wait.until(lambda d: not checkbox.is_selected())
        return True
    
    def consult_user(self, username):
        user_row = self._find_user_row(username)
        consult_link = user_row.find_element(By.CLASS_NAME, "fa-info-circle")
        consult_link.click()
        self.picture.take_screenshot(f"{username}_consult")
        close_button = self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/div/div/div/div/div[2]/form/div[2]/div/button')))
        close_button.click()
        return True

    def modify_user(self, username='', new_userName='', name='', email='', type='', profile='', language='', level=''):
        try:
            self.no_data.scroll_to_top()
            self.search(UserName=username)
            user_row = self._find_user_row(username)
            modify_link = user_row.find_element(By.CLASS_NAME, "fa-edit")
            if not user_row:
                raise Exception("User Profile not found")
            modify_link.click()
            
            if new_userName:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/div/div/div/div/div[2]/form/div[1]/div[1]/div[1]/div/input')))
                input.clear()
                input.send_keys(new_userName)
            if name:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/div/div/div/div/div[2]/form/div[1]/div[1]/div[2]/input')))
                input.clear()
                input.send_keys(name)
            if email:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/div/div/div/div/div[2]/form/div[1]/div[1]/div[3]/div/div/input')))
                input.clear()
                input.send_keys(email)
            if type:
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/div/div/div/div/div[2]/form/div[1]/div[2]/div[1]/enum-select/div/div[1]'))).click()
                self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/div/div/div/div/div[2]/form/div[1]/div[2]/div[1]/enum-select/div/div[1]/input'))).send_keys(type, Keys.ENTER)
            if profile:
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/div/div/div/div/div[2]/form/div[1]/div[2]/div[3]/select-profile/div/div[1]'))).click()
                self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/div/div/div/div/div[2]/form/div[1]/div[2]/div[3]/select-profile/div/div[1]/input'))).send_keys(profile, Keys.ENTER)
            if language:
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/div/div/div/div/div[2]/form/div[1]/div[2]/div[4]/select-language/div/div[1]'))).click()
                self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/div/div/div/div/div[2]/form/div[1]/div[2]/div[4]/select-language/div/div[1]/input'))).send_keys(language, Keys.ENTER)
            if level:
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/div/div/div/div/div[2]/form/div[1]/div[2]/div[5]/select-level/div/div[1]'))).click()
                self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/div/div/div/div/div[2]/form/div[1]/div[2]/div[5]/select-level/div/div[1]/input'))).send_keys(level, Keys.ENTER)
           
            button = self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/div/div/div/div/div[2]/form/div[2]/div/button[2]')))
            button.click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            try:
                self.wait.until(EC.element_to_be_clickable((By.XPATH, "/html/body/div[2]/div[2]/div/div/div/div/div[4]/button"))).click()
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/div/div/div/div/div[2]/form/div[2]/div/button[1]'))).click()
            except:
                raise e
            
    def delete_user(self, username):
        try:
            user_row = self._find_user_row(username)
            delete_link = user_row.find_element(By.CLASS_NAME, "fa-trash")
            if not user_row:
                raise Exception("User Profile not found")
            self.driver.execute_script("arguments[0].scrollIntoView(true);", delete_link)
            delete_link.click()
            yes_button = self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/div/div[2]/div/div/div/div/div[4]/button[1]')))
            yes_button.click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e     
            

    def ResetPassword(self):
        try:
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="check1"]'))).click()
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/div/div/div/div/div[2]/div/div[1]/div[1]/button[1]'))).click()
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/div/div[2]/div/div/div/div/div[4]/button[1]'))).click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/div/div[2]/div/div/div/div/div[4]/button'))).click()
            raise e
            
    
    def Action(self, action):
        try:
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="check1"]'))).click()
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/div/div/div/div/div[2]/div/div[1]/div[1]/button[2]'))).click()
            if action == 'suspend':
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/div/div[2]/div/div/div/div/div[4]/button[1]'))).click()
                self.wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@class='btn btn-danger']//span[text()='Yes']"))).click()
            elif action=='active':
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/div/div[2]/div/div/div/div/div[4]/button[2]'))).click()
                self.wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@class='btn btn-danger']//span[text()='Yes']"))).click()
            else:
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/div/div[2]/div/div/div/div/div[4]/button[3]'))).click()
                self.wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@class='btn btn-danger']//span[text()='Yes']"))).click()
                self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.handle_error_popup()
            raise e
        
    
