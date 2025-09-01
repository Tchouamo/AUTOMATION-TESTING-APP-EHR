from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from utilities.screenshot_utils import ScreenshotUtils
from utilities.no_data_pop_message import pop_Message
from locators.locators import Locators
import time

class LoanTypePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Locators.attent)
        self.picture = ScreenshotUtils(driver)
        self.no_data = pop_Message(driver)

        self.delete_confirm_button="/html/body/div/div[2]/div/div/div/div/div[4]/button[1]"


        # Search Fields
        self.code_field = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[1]/input'
        self.libelle_field = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[2]/input'
        self.search_button = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[3]/button'
        
        # Add/Edit Fields
        self.add_button = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[1]/button'
        self.add_code_field = '//*[@id="typePret"]/div/div/form/div[2]/div/div/div[1]/input'
        self.add_libelle_field = '//*[@id="typePret"]/div/div/form/div[2]/div/div/div[2]/input'
        self.save_button = '//*[@id="typePret"]/div/div/form/div[3]/div/button[2]'


    def search_loan_type(self, code="", libelle=""):
        try:
            if code:
                self.wait.until(EC.presence_of_element_located((By.XPATH, self.code_field))).send_keys(code)
            if libelle:
                self.wait.until(EC.presence_of_element_located((By.XPATH, self.libelle_field))).send_keys(libelle)
            self.wait.until(EC.element_to_be_clickable((By.XPATH, self.search_button))).click()
        except:
            self.no_data.check_and_handle_popup()

    def add_loan_type(self, code, libelle):
            try:
                self.wait.until(EC.element_to_be_clickable((By.XPATH, self.add_button))).click()
                self.wait.until(EC.presence_of_element_located((By.XPATH, self.add_code_field))).send_keys(code)
                self.wait.until(EC.presence_of_element_located((By.XPATH, self.add_libelle_field))).send_keys(libelle)
                self.wait.until(EC.presence_of_element_located((By.XPATH, self.save_button))).click()
                self.no_data.close_success_popup_if_visible()
            except:
                self.no_data.handle_error_popup()
                 
                 

    def consult_loan_type(self, code):
        try:
            row = self.no_data._find_row(code)
            if not row:
                self.picture.take_screenshot("loan_type_not_found")
                return False
            row.find_element(By.XPATH, f"//tr[td/a[text()='{code}']]//a[@title='Consult']").click()
            
            self.picture.take_screenshot(f"{code}_consult")
            close_button = self.wait.until(EC.element_to_be_clickable((By.CLASS_NAME, 'close')))
            close_button.click()
            return True
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e

    def modify_loan_type(self, code='', libelle=''):
        try:
            row = self.no_data._find_row(code)
            row.find_element(By.XPATH, f"//tr[td/a[text()='{code}']]//a[@title='Modify']").click()

            if libelle:
                libe = self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="typePret"]/div/div/form/div[2]/div/div/div[2]/input')))
                libe.clear()
                libe.send_keys(libelle)
            # Save
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="typePret"]/div/div/form/div[3]/div/button[2]'))).click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e

    def delete_loan_type(self, code):
        try:
            row = self.no_data._find_row(code)
            if not row:
                raise Exception("type of loan not found")
            row.find_element(By.XPATH, f"//tr[td/a[text()='{code}']]//a[@title='Delete']").click()
            yes_btn = self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/div/div[2]/div/div/div/div/div[4]/button[1]')))
            yes_btn.click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e