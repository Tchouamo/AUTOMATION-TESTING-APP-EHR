from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from utilities.screenshot_utils import ScreenshotUtils
from utilities.no_data_pop_message import pop_Message
from locators.locators import Locators
import time


class TrainingOfferPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Locators.attent)
        self.no_data = pop_Message(driver)
        self.picture = ScreenshotUtils(driver)

    def search(self, code='', designation=''):
        try:
            if code:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[1]/input')))
                input.clear()
                input.send_keys(code)
            if designation:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, "/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[2]/input")))
                input.clear()
                input.send_keys(designation)
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[3]/button'))).click()
            return False
        except Exception as e:
            self.no_data.handle_error_popup()
            raise e

    def add(self, designation, enterpriseFormation, typeFormation, categoryFormation, trainingLevel, Cost, duration, file_path, trainingObjective, TrainingDescription):
        try:
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[1]/button'))).click()
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="trainingOffer"]/div/div/form/div[2]/div/div/div/ul/li[1]/a'))).click()
            try:
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="trainingOffer"]/div/div/form/div[2]/div/div/div/div/div[1]/div/div[1]/input'))).send_keys(designation)
                self.no_data._select_by_enter('//*[@id="trainingOffer"]/div/div/form/div[2]/div/div/div/div/div[1]/div/div[2]/select-company-trainer/div/div[1]/input', enterpriseFormation)
                self.no_data._select_by_enter('//*[@id="trainingOffer"]/div/div/form/div[2]/div/div/div/div/div[1]/div/div[3]/select-type-formation/div/div[1]/input', typeFormation)
                self.no_data._select_by_enter('//*[@id="trainingOffer"]/div/div/form/div[2]/div/div/div/div/div[1]/div/div[4]/select-categorie-formation/div/div[1]/input', categoryFormation)
                self.no_data._select_by_enter('//*[@id="trainingOffer"]/div/div/form/div[2]/div/div/div/div/div[1]/div/div[5]/select-level-formation/div/div[1]/input', trainingLevel)
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="trainingOffer"]/div/div/form/div[2]/div/div/div/div/div[1]/div/div[6]/input'))).send_keys(Cost)
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="trainingOffer"]/div/div/form/div[2]/div/div/div/div/div[1]/div/div[7]/input'))).send_keys(duration)
                file_input = self.wait.until(EC.presence_of_element_located((By.XPATH, '//input[@type="file" and @accept=".xlsx"]')))
                file_input.send_keys(file_path)
            except:
                return False
            try:
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="trainingOffer"]/div/div/form/div[2]/div/div/div/ul/li[2]/a'))).click()
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="trainingOffer"]/div/div/form/div[2]/div/div/div/div/div[2]/div[1]/textarea'))).send_keys()
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="trainingOffer"]/div/div/form/div[2]/div/div/div/div/div[2]/div[2]/textarea'))).send_keys()
            except:
                return False
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="trainingOffer"]/div/div/form/div[3]/div/button[2]'))).click()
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
            row.find_element(By.XPATH, f"//tr[td[a[text()='{code}']]]//a[@title='Consult']").click()
            self.picture.take_screenshot(f"{code}_consult")
            wait = WebDriverWait(self.driver, Locators.attent)
            close_button = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, 'close')))
            close_button.click()
            return True
        except Exception as e:
            self.no_data.handle_error_popup()
            raise e

    def modify(self, code='', new_designation=''):
        try:
            row = self.no_data._find_row(code)
            if not row:
                raise Exception("Category_Formation not found")
            row.find_element(By.XPATH, f"//tr[td[a[text()='{code}']]]//a[@title='Modify']").click()
            if new_designation:
                designation_input = self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="companyTrainer"]/div/div/form/div[2]/div/div/div[1]/input')))
                designation_input.clear()
                designation_input.send_keys(new_designation)
            button = self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="companyTrainer"]/div/div/form/div[3]/div/button[2]')))
            button.click()
            self.no_data.close_success_popup_if_visible()
            return True
        except Exception as e:
            self.no_data.handle_error_popup()
            raise e

    def delete(self, code):
        try:
            row = self.no_data._find_row(code)
            if not row:
                raise Exception("Category_Formation not found")
            row.find_element(By.XPATH, f"//tr[td[a[text()='{code}']]]//a[@title='Delete']").click()
            yes_button = self.wait.until(EC.presence_of_element_located((By.XPATH, '')))
            yes_button.click()
            self.no_data.close_success_popup_if_visible()
            return True
        except Exception as e:
            self.no_data.handle_error_popup()
            raise e
