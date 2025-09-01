from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from utilities.screenshot_utils import ScreenshotUtils
from utilities.no_data_pop_message import pop_Message
from locators.locators import Locators
import time

class EtapeRecruitmentPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Locators.attent)
        self.picture = ScreenshotUtils(driver)
        self.no_data = pop_Message(driver)


    def search(self, code='', designation=''):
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
            return False
        except Exception as e:
            self.no_data.check_and_handle_popup()
            raise e

    def add(self, code='', designation='', ScoreMin='', ScoreMax='', type='', ParentStage=''):
        try:
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[1]/button'))).click()
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="code_etapeRecrutement"]'))).send_keys(code)
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="etapeRecrutement"]/div/div/form/div[2]/div/div/div[2]/input'))).send_keys(designation)
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="eliminatoire"]'))).send_keys(ScoreMin)
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="max"]'))).send_keys(ScoreMax)
            self.no_data._select_by_enter('//*[@id="text-input"]', type)
            if ParentStage:
                self.no_data._select_by_enter('//*[@id="etapeRecrutement"]/div/div/form/div[2]/div/div/div[6]/select-etape-recrutement/div/div[1]/input', ParentStage)
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="etapeRecrutement"]/div/div/form/div[3]/div/button[2]'))).click()
            self.no_data.close_success_popup_if_visible()
            return True
        except Exception as e:
            self.no_data.handle_error_popup()
            raise e

    def consult(self, code):
        try:
            row = self.no_data._find_row(code)
            if not row:
                return False
            row.find_element(By.CSS_SELECTOR, "a[title='Consult']").click()
            self.picture.take_screenshot(f"{code}_consult")
            close_button = self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="etapeRecrutement"]/div/div/form/div[3]/div/button')))
            close_button.click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.handle_error_popup()
            raise e

    def modify(self, code='', new_designation='', new_ScoreMin='', new_ScoreMax='', new_type='', newPrentStage=''):
        try:
            row = self.no_data._find_row(code)
            if not row:
                raise Exception("RECRUITMENT STAGE not found")
            row.find_element(By.CSS_SELECTOR, "a[title='Modify']").click()
            if new_designation:
                input = self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="etapeRecrutement"]/div/div/form/div[2]/div/div/div[2]/input')))
                input.clear()
                input.send_keys(new_designation)
            if new_ScoreMin:
                input = self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="eliminatoire"]')))
                input.clear()
                input.send_keys(new_designation)
            if new_ScoreMax:
                input = self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="max"]')))
                input.clear()
                input.send_keys(new_ScoreMax)
            if new_type:
                self.no_data._select_by_enter('/html/body/ui-view/div[2]/main/div/ui-view/ui-view/ng-include/div/div/div/form/div[2]/div/div/div[5]/div/select', new_type)
            if newPrentStage:
                self.no_data._select_by_enter('//*[@id="etapeRecrutement"]/div/div/form/div[2]/div/div/div[6]/select-etape-recrutement/div/div[1]/input', newPrentStage)
            
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="etapeRecrutement"]/div/div/form/div[3]/div/button[2]'))).click()
            self.no_data.close_success_popup_if_visible()
            return True
        except Exception as e:
            self.no_data.handle_error_popup()
            raise e

    def delete(self, code):
        try:
            row = self.no_data._find_row(code)
            if not row:
                raise Exception("STAGE not found")
            row.find_element(By.CSS_SELECTOR, "a[title='Delete']").click()
            yes_button = self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/div/div[2]/div/div/div/div/div[4]/button[1]')))
            yes_button.click()
            self.no_data.check_and_handle_popup()
            self.no_data.close_success_popup_if_visible()
            return True
        except Exception as e:
            self.no_data.handle_error_popup()
            raise e
