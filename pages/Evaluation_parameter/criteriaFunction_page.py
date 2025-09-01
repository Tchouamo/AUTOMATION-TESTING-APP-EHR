from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from utilities.no_data_pop_message import pop_Message
from locators.locators import Locators
from utilities.screenshot_utils import ScreenshotUtils
import time

class CriteriaFunctionPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Locators.attent)
        self.picture = ScreenshotUtils(driver)
        self.no_data = pop_Message(driver)

        #Locators
        self.delete_icon = './/i[contains(@class, "fa-trash")]'
        self.modify_icon = './/a[@title="Modify"]'
        self.delete_confirm_button = '/html/body/div/div[2]/div/div/div/div/div[4]/button[1]'
        self.consult_icon = './/a[@title="Consult"]'


    def search_by_function(self, function_name):
        try:
            self.no_data._select_by_enter('/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[1]/select-fonction/div/div[1]/input', function_name)
            self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[3]/button'))).click()
        except:
            self.no_data.check_and_handle_popup()

    def add_criteria_standards(self, function_name, criterion_list:list[dict]):
        try:
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[1]/button'))).click()
            
            self.no_data._select_by_enter('//*[@id="critereParFonction"]/div/div/form/div[2]/div/div[1]/div/select-fonction/div/div[1]/input', function_name)

            for criterion in criterion_list:
                # Select Criterion
                self.no_data._select_by_enter('//*[@id="critereParFonction"]/div/div/form/div[2]/div/div[2]/div/div/div[2]/div[1]/div[1]/select-indicateur/div/div[1]/input', criterion[0])
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="critereParFonction"]/div/div/form/div[2]/div/div[2]/div/div/div[2]/div[1]/div[2]/div/input'))).send_keys(criterion[1])
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="critereParFonction"]/div/div/form/div[2]/div/div[2]/div/div/div[2]/div[1]/div[3]/button'))).click()
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="critereParFonction"]/div/div/form/div[3]/div/button[2]'))).click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e
            
            

    def consult(self, code):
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
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e
        
    def delete(self, code):
        try:
            row = self.no_data._find_row(code)
            row.find_element(By.CSS_SELECTOR, Locators.delete_icon).click()
            yes_btn = self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/div/div[2]/div/div/div/div/div[4]/button[1]')))
            yes_btn.click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e
        
    def modify(self, code: str, criterions: list[str]):
        try:
            row = self.no_data._find_row(code)
            if not row:
                return False
            row.find_element(By.CSS_SELECTOR, Locators.modify_icon).click()
            for criterion in criterions:
                # Select Criterion
                self.no_data._select_by_enter('//*[@id="critereParFonction"]/div/div/form/div[2]/div/div[2]/div/div/div[2]/div[1]/div[1]/select-indicateur/div/div[1]/input', criterion[0])
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="critereParFonction"]/div/div/form/div[2]/div/div[2]/div/div/div[2]/div[1]/div[2]/div/input'))).send_keys(criterion[1])
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="critereParFonction"]/div/div/form/div[2]/div/div[2]/div/div/div[2]/div[1]/div[3]/button'))).click()
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="critereParFonction"]/div/div/form/div[3]/div/button[2]'))).click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e
        