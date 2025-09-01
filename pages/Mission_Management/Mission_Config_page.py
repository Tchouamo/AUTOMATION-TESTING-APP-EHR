from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from utilities.screenshot_utils import ScreenshotUtils
from utilities.no_data_pop_message import pop_Message
from selenium.webdriver.common.keys import Keys
from locators.locators import Locators
import time

class MissionConfigPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Locators.attent)
        self.picture = ScreenshotUtils(driver)
        self.no_data = pop_Message(driver)

    def search_mission(self, code="", designation=""):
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
            return True
        except Exception as e:
            self.no_data.check_and_handle_popup()
            raise e

    def add_mission(self, code, designation, delayDate, color, prorata, amount):
        try:
            # Click "Add" button
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[1]/button'))).click()

            # Fill form fields
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="code_typeMission"]'))).send_keys(code)
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="nodeMission"]/div/div/form/div[2]/div/div[1]/div[2]/input'))).send_keys(designation)
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="nodeMission"]/div/div/form/div[2]/div/div[1]/div[3]/input'))).send_keys(delayDate)

            # Color field
            color_input = self.wait.until(EC.presence_of_element_located((By.NAME, "couleur")))
            color_input.clear()
            color_input.send_keys(color)

            # Add allocations if provided
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="nodeMission"]/div/div/form/div[2]/div/div[2]/div/div/div/div/table/tbody/tr[1]/td[1]/label/span[2]'))).click()
    
            if prorata=='yes':
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="fee"]/div/div/form/div[2]/div/div/div[3]/label[2]/span[2]'))).click()
            self.no_data._select_by_enter('//*[@id="fee"]/div/div/form/div[2]/div/div/div[4]/async-enum-select/div/div[1]/input', 'fixe')
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="fee"]/div/div/form/div[2]/div/div/div[5]/input'))).send_keys(amount)
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="fee"]/div/div/form/div[3]/div/button[2]'))).click()
            # Save mission
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="nodeMission"]/div/div/form/div[3]/div/button[2]'))).click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e

                
    def consult_mission(self, code):
        try:
            row = self.no_data._find_row(code)
            if not row:
                return False
            row.find_element(By.XPATH, "//a[@title='Consult']/i[@class='fa fa-info-circle icon-color-info']").click()
            
            self.picture.take_screenshot(f"{code}_consult")
            close_button = self.wait.until(EC.element_to_be_clickable((By.CLASS_NAME, 'close')))
            close_button.click()
        except Exception as e:
            self.no_data.handle_error_popup()
            raise e

    def modify_mission(self, code='', new_designation='', delayDate='', color='', prorata='', amount=''):
        try:
            row = self.no_data._find_row(code)
            if not row:
                raise Exception("Mission not found")
            row.find_element(By.XPATH, "//a[@title='Modify']/i[@class='fa fa-edit icon-color-edit']").click()
            if new_designation:
                input = self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="nodeMission"]/div/div/form/div[2]/div/div[1]/div[2]/input')))
                input.clear()
                input.send_keys(new_designation)
            if delayDate:
                input = self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="nodeMission"]/div/div/form/div[2]/div/div[1]/div[3]/input')))
                input.clear()
                input.send_keys(delayDate)
            if color:
                color_input = self.wait.until(EC.presence_of_element_located((By.NAME, "couleur")))
                color_input.clear()
                color_input.send_keys(color)
            if prorata=='yes':
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="nodeMission"]/div/div/form/div[2]/div/div[2]/div/div/div/div/table/tbody/tr[1]/td[4]/button'))).click()
                self.driver.find_element(By.XPATH, '//*[@id="fee"]/div/div/form/div[2]/div/div/div[3]/label[2]/span[2]').click()
                if amount:
                    input=self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="fee"]/div/div/form/div[2]/div/div/div[5]/input')))
                    input.clear()
                    input.send_keys(amount)
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="fee"]/div/div/form/div[3]/div/button[2]'))).click()
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="nodeMission"]/div/div/form/div[3]/div/button[2]'))).click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.handle_error_popup()
            raise e

    def delete_mission(self, code):
        try:
            row = self.no_data._find_row(code)
            if not row:
                raise Exception("Expense not found")
            row.find_element(By.XPATH, "//a[@title='Delete']/i[@class='fa fa-trash icon-color-delete']").click()
            yes_btn = self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/div/div[2]/div/div/div/div/div[4]/button[1]')))
            yes_btn.click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.handle_error_popup()
            raise e