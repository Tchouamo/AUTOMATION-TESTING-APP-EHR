from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from utilities.screenshot_utils import ScreenshotUtils
from selenium.webdriver.common.keys import Keys
from utilities.no_data_pop_message import pop_Message
from locators.locators import Locators
import time

class MedicalExaminationPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Locators.attent)
        self.picture = ScreenshotUtils(driver)
        self.no_data = pop_Message(driver)       

    def search(self, code='', libelle=''):
        try:
            if code:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[1]/input')))
                input.clear()
                input.send_keys(code)
            if libelle:
                self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[2]/input')))
                input.clear()
                input.send_keys(libelle)
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[3]/button'))).click()
            return False
        except Exception as e:
            self.no_data.check_and_handle_popup()
            raise e

    def add(self, libelle, prix, description, medecin, laboratories):
        try:
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[1]/button'))).click()
            
            try:
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="typeExamen"]/div/div/form/div[2]/div[3]/div/div/div[1]/div[1]/input'))).send_keys(libelle)
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="typeExamen"]/div/div/form/div[2]/div[3]/div/div/div[1]/div[2]/input'))).send_keys(prix)
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="typeExamen"]/div/div/form/div[2]/div[3]/div/div/div[2]/div/textarea'))).send_keys(description)
            except:
                return False
            try:
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="typeExamen"]/div/div/form/div[2]/div[1]/ul/li[2]/a'))).click()
                for med in medecin:
                    self.no_data._select_by_enter('//*[@id="typeExamen"]/div/div/form/div[2]/div[3]/div/div/div[1]/div[1]/div/select-medecin/div/div[1]/input', med)
                    self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="typeExamen"]/div/div/form/div[2]/div[3]/div/div/div[1]/div[2]/button'))).click()
            except:
                return False
            try:
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="typeExamen"]/div/div/form/div[2]/div[1]/ul/li[3]/a'))).click()
                for lab in laboratories:
                    self.no_data._select_by_enter('//*[@id="typeExamen"]/div/div/form/div[2]/div[3]/div/div/div[1]/div[1]/div/select-laboratoires/div/div[1]/input', lab)
                    self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="typeExamen"]/div/div/form/div[2]/div[3]/div/div/div[1]/div[2]/button'))).click()
            except:
                return False
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="typeExamen"]/div/div/form/div[3]/div/button[2]'))).click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.handle_error_popup()
            raise e

    def consult(self, code):
        try:
            row = self.no_data._find_row(code)
            if not row:
                return False
            row.find_element(By.XPATH, "//a[@title='Consult']").click()
            self.picture.take_screenshot(f"{code}_consult")
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="typeExamen"]/div/div/form/div[2]/div[1]/ul/li[2]/a'))).click()
            self.picture.take_screenshot(f"{code}_consult_Approved_Doctors")
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="typeExamen"]/div/div/form/div[2]/div[1]/ul/li[3]/a'))).click()
            self.picture.take_screenshot(f"{code}_consult_Lab")
            close_button = self.wait.until(EC.element_to_be_clickable((By.CLASS_NAME, 'close')))
            close_button.click()
        except Exception as e:
            self.no_data.handle_error_popup()
            raise e

    def modify(self, code='', libelle='', prix='', description='', medecin='', laboratories=''):
        try:
            row = self.no_data._find_row(code)
            if not row:
                raise Exception("Examination not found")
            row.find_element(By.XPATH, "//a[@title='Modify']").click()
            if libelle:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="typeExamen"]/div/div/form/div[2]/div[3]/div/div/div[1]/div[1]/input')))
                input.clear()
                input.send_keys(libelle)
            if prix:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="typeExamen"]/div/div/form/div[2]/div[3]/div/div/div[1]/div[2]/input')))
                input.clear()
                input.send_keys(prix)
            if description:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="typeExamen"]/div/div/form/div[2]/div[3]/div/div/div[2]/div/textarea')))
                input.clear()
                input.send_keys(description)
            if medecin:
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="typeExamen"]/div/div/form/div[2]/div[1]/ul/li[2]/a'))).click()
                for med in medecin:    
                    self.no_data._select_by_enter('//*[@id="typeExamen"]/div/div/form/div[2]/div[3]/div/div/div[1]/div[1]/div/select-medecin/div/div[1]/input', med)
                    self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="typeExamen"]/div/div/form/div[2]/div[3]/div/div/div[1]/div[2]/button'))).click()
            if laboratories:
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="typeExamen"]/div/div/form/div[2]/div[1]/ul/li[3]/a'))).click()
                for lab in laboratories:
                    self.no_data._select_by_enter('//*[@id="typeExamen"]/div/div/form/div[2]/div[3]/div/div/div[1]/div[1]/div/select-laboratoires/div/div[1]/input', lab)
                    self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="typeExamen"]/div/div/form/div[2]/div[3]/div/div/div[1]/div[2]/button'))).click()
            button = self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="typeExamen"]/div/div/form/div[3]/div/button[2]')))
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
                raise Exception("Examination not found")
            row.find_element(By.XPATH, "//a[@title='Delete']").click()
            yes_button = self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/div/div[2]/div/div/div/div/div[4]/button[1]')))
            yes_button.click()
            self.no_data.check_and_handle_popup()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e
