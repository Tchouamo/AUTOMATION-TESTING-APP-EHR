from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from utilities.screenshot_utils import ScreenshotUtils
from utilities.no_data_pop_message import pop_Message
from locators.locators import Locators
import time

from selenium.webdriver.common.keys import Keys

class natureJustification_Page:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Locators.attent)
        self.picture = ScreenshotUtils(driver)
        self.no_data = pop_Message(driver)


        # Locators
        self.search_button = '//button[contains(@class, "rc-btn-search")]'
        # Add
        self.add_button = '//button[contains(@class,"rc-btn-add")]'
        self.save_button = '//button[contains(@class,"rc-btn-save")]'

        # Table rows
        self.table_rows = '//table/tbody/tr'
        self.consult_icon = './/a[@title="Consult"]'
        self.modify_icon = './/a[@title="Modify"]'
        self.delete_icon = 'td i.fa-trash'


    def search(self, code="", designation=""):
        try:    
            if code:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[1]/input')))
                input.clear()
                input.send_keys(code)
            if designation:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[2]/input')))
                input.clear()
                input.send_keys(designation)
            self.wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'Search')]"))).click()
        except:    
            self.no_data.check_and_handle_popup()

    def consult(self, code):
        try:
            self.no_data.scroll_to_top()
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
            self.picture.take_screenshot("consult_error")
            raise e

    def modify(self, code='', support_doc=''):
        try:
            row = self.no_data._find_row(code)
            if not row:
                raise Exception("Nature of Justification not found")
            row.find_element(By.XPATH, self.modify_icon).click()

            if support_doc:
                for doc in support_doc:
                    prop_dropdown = self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="natureJustificatif"]/div/div/form/div[2]/div/div[2]/div/table-type-justificatif/div/div/div/div[2]/div[1]/div[1]/select-type-justificatif/div/div[1]/input')))
                    prop_dropdown.click()
                    prop_dropdown.send_keys(doc)
                    prop_dropdown.send_keys(Keys.ENTER)
                    self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="natureJustificatif"]/div/div/form/div[2]/div/div[2]/div/table-type-justificatif/div/div/div/div[2]/div[1]/div[2]/button'))).click()
            self.no_data.scroll_to_bottom()
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="natureJustificatif"]/div/div/form/div[3]/div/button[2]'))).click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e

    def add_nature_justif(self, code, designation, justificatif_list):
        try:
            self.no_data.scroll_to_top()
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[1]/button'))).click()
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="natureJustificatif"]/div/div/form/div[2]/div/div[1]/div[1]/input'))).send_keys(code)
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="natureJustificatif"]/div/div/form/div[2]/div/div[1]/div[2]/input'))).send_keys(designation)

            for justificatif in justificatif_list:
                prop_dropdown = self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="natureJustificatif"]/div/div/form/div[2]/div/div[2]/div/table-type-justificatif/div/div/div/div[2]/div[1]/div[1]/select-type-justificatif/div/div[1]/input')))
                prop_dropdown.click()
                prop_dropdown.send_keys(justificatif)
                prop_dropdown.send_keys(Keys.ENTER)
                self.wait.until(EC.presence_of_element_located((By.XPATH,'//*[@id="natureJustificatif"]/div/div/form/div[2]/div/div[2]/div/table-type-justificatif/div/div/div/div[2]/div[1]/div[2]/button'))).click()
            self.no_data.scroll_to_bottom()
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="natureJustificatif"]/div/div/form/div[3]/div/button[2]'))).click()    
            self.no_data.close_success_popup_if_visible()
        except Exception :
            self.no_data.handle_error_popup()
            return True
        
    def delete(self, code):
        try:
            row = self.no_data._find_row(code)
            if not row:
                raise Exception("Nature of Justification not found")
            row.find_element(By.CSS_SELECTOR, self.delete_icon).click()
            yes_btn = self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/div/div[2]/div/div/div/div/div[4]/button[1]')))
            yes_btn.click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e