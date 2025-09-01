from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
import os, time
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support import expected_conditions as EC
from utilities.screenshot_utils import ScreenshotUtils
from utilities.no_data_pop_message import pop_Message
from locators.locators import Locators


from selenium.common.exceptions import TimeoutException
from selenium import webdriver




class DataLoadingPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Locators.attent)
        self.picture = ScreenshotUtils(driver)
        self.no_data = pop_Message(driver)  

        # Search fields
        self.search_id_field = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[1]/input'
        self.search_type_select = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[2]/enum-select/div/div[1]'
        self.search_status_select = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[3]/enum-select/div/div[1]'
        self.search_button = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[4]/button'

        # Add button
        self.add_button = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[1]/button'

    
    def search(self, id_value=""):
        wait = self.wait  # assume WebDriverWait instance is already available

        # Fill in the ID
        if id_value:
            id_input = wait.until(EC.presence_of_element_located((By.XPATH, "/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[1]/input")))
            id_input.clear()
            id_input.send_keys(id_value)

        # Click the Search button
        self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[4]/button'))).click()
        self.no_data.check_and_handle_popup()

    def consult_by_id(self, target_id):
        try:
            row = self.no_data._find_row(target_id)
            if not row:
                raise Exception("Row not found")
            row.find_element(By.CSS_SELECTOR, Locators.consult_icon).click()
            self.picture.take_screenshot(f"{target_id}_consult")
            wait = WebDriverWait(self.driver, Locators.attent)
            close_button = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, 'close')))
            close_button.click()
            return True
        except:
            return False

    def download_by_id(self, target_id):
        try:
            row = self.no_data._find_row(target_id)
            if not row:
                raise Exception("Row not found")
            row.find_element(By.CLASS_NAME, "fa-print").click()

            # Optional: wait until the file appears in the download directory
            self._wait_for_download(target_id)
            return True
        except:
            return False

    def _wait_for_download(self, target_id, timeout=3):
        download_dir = r"C:\Users\delph\Downloads"
        end_time = time.time() + timeout
        while time.time() < end_time:
            files = os.listdir(download_dir)
            for file in files:
                if target_id in file and file.endswith(".xlsx") and not file.endswith(".crdownload"):
                    return
            
        raise Exception("Download did not complete in time.")

            
    def add_data_upload(self, description, type_value, file_path):
        try:

            # Click the "Add" button
            add_btn = self.wait.until(EC.element_to_be_clickable((By.XPATH, self.add_button)))
            add_btn.click()

            # Fill in the description field
            desc_input = self.wait.until(EC.presence_of_element_located((By.XPATH, '//input[@ng-model="vm.record.description"]')))
            desc_input.clear()
            desc_input.send_keys(description)

            # Select type from the Angular async-enum-select dropdown
            self.no_data._select_by_enter('//*[@id="dataUpload"]/div/div/form/div[2]/div/div/div[2]/div/div[3]/async-enum-select/div/div[1]/input', type_value)
            # Upload Excel file
            file_input = self.wait.until(EC.element_to_be_clickable((By.NAME, "files")))
            file_input.send_keys(file_path)

            # Click the "Upload" button (may initially be disabled until a file is selected)
            upload_btn = self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="dataUpload"]/div/div/form/div[3]/div/button[2]')))
            upload_btn.click()
            self.no_data.close_success_popup_if_visible()
        except:
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/div[2]/div[2]/div/div/div/div/div[4]/button'))).click()  
                