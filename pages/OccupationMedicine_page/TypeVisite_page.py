from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from utilities.screenshot_utils import ScreenshotUtils
from utilities.no_data_pop_message import pop_Message
from locators.locators import Locators
from selenium.webdriver.common.keys import Keys
import time

class TypeVisistePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Locators.attent)
        self.picture = ScreenshotUtils(driver)
        self.no_data = pop_Message(driver)       

    def search(self, label='', sendDate='', periodical=''):
        try:
            if label:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[1]/input')))
                input.clear()
                input.send_keys(label)
            if sendDate:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="dateConvoc"]')))
                input.clear()
                input.send_keys(sendDate)
            if periodical:
                self.no_data._select_by_enter_one_text('/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[3]/select', periodical)
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[4]/button'))).click()
            return False
        except Exception as e:
            self.no_data.check_and_handle_popup()
            raise e

    def add(self, libelle='', alertDate='', evenementiel='', daysBefore='', autoConvoc='', examination=''):
        try:
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[1]/button'))).click()
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="typeVisite"]/div/div/form/div[2]/div[1]/ul/li[1]/a'))).click()
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="typeVisite"]/div/div/form/div[2]/div[3]/div/div/div[1]/div/input'))).send_keys(libelle)
            if alertDate:
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="exampleRadios1"]'))).click()
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/ng-include/div/div/div/form/div[2]/div[3]/div/div/div[2]/div[2]/input')))
                input.send_keys(alertDate)
            if evenementiel:
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="typeVisite"]/div/div/form/div[2]/div[3]/div/div/div[3]/div[1]/div/input'))).click()
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="periode"]'))).click()
                if evenementiel=='embauche':
                    self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="periode"]/option[2]'))).click()
                else:
                    self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="periode"]/option[3]'))).click()
                    self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="typeVisite"]/div/div/form/div[2]/div[3]/div/div/div[4]/div[1]/input'))).send_keys(daysBefore)
            if autoConvoc=='yes':
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="typeVisite"]/div/div/form/div[2]/div[3]/div/div/div[4]/div[2]/label[2]/span[2]'))).click()
            if examination:
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="typeVisite"]/div/div/form/div[2]/div[1]/ul/li[2]/a'))).click()
                self.no_data._select_by_enter('//*[@id="typeVisite"]/div/div/form/div[2]/div[3]/div/div/div[1]/div[1]/div/select-type-examen/div/div[1]/input', examination)
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="typeVisite"]/div/div/form/div[2]/div[3]/div/div/div[1]/div[2]/button'))).click()
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="typeVisite"]/div/div/form/div[3]/div/button[2]'))).click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.handle_error_popup()
            raise e

    def consult(self, code):
        try:
            row = self.no_data._find_row(code)
            if not row:
                raise Exception("Medical_Visist not found")
            row.find_element(By.XPATH, "//a[@title='Consult']").click()
            self.picture.take_screenshot(f"{code}_configuration")
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="typeVisite"]/div/div/form/div[2]/div[1]/ul/li[2]/a'))).click()
            self.picture.take_screenshot(f"{code}_examination_to_do")
            close_button = self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="typeVisite"]/div/div/form/div[3]/div/button')))
            close_button.click()
        except Exception as e:
            self.no_data.handle_error_popup()
            raise e

    def modify(self, code='', libelle='', alertDate='', evenementiel='', daysBefore='', autoConvoc='', examination=''):
        try:
            row = self.no_data._find_row(code)
            if not row:
                raise Exception("Medical_Visist not found")
            row.find_element(By.XPATH, "//a[@title='Modify']").click()
            try:
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="typeVisite"]/div/div/form/div[2]/div[1]/ul/li[1]/a'))).click()
                if libelle:
                    input=self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="typeVisite"]/div/div/form/div[2]/div[3]/div/div/div[1]/div/input')))
                    input.clear()
                    input.send_keys(libelle)
                if alertDate:
                    self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="exampleRadios1"]'))).click()
                    self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="dateConvoc"]'))).send_keys(alertDate)
                if evenementiel:
                    self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="typeVisite"]/div/div/form/div[2]/div[3]/div/div/div[3]/div[1]/div/input'))).click()
                    self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="periode"]'))).click()
                    if evenementiel=='embauche':
                        self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="periode"]/option[2]'))).click()
                    else:
                        self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="periode"]/option[3]'))).click()
                if daysBefore:
                    input=self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="typeVisite"]/div/div/form/div[2]/div[3]/div/div/div[4]/div[1]/input')))
                    input.clear()
                    input.send_keys(daysBefore)
                if autoConvoc=='yes':
                    input=self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="typeVisite"]/div/div/form/div[2]/div[3]/div/div/div[4]/div[2]/label[2]/input')))
            except:
                return True
            try:
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="typeVisite"]/div/div/form/div[2]/div[1]/ul/li[2]/a'))).click()
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="typeVisite"]/div/div/form/div[2]/div[3]/div/div/div[1]/div[1]/div/select-type-examen/div/div[1]'))).click()
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="typeVisite"]/div/div/form/div[2]/div[3]/div/div/div[1]/div[1]/div/select-type-examen/div/div[1]/input'))).send_keys(examination, Keys.ENTER)
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="typeVisite"]/div/div/form/div[2]/div[3]/div/div/div[1]/div[2]/button'))).click()
            except:
                return True
            button = self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="typeVisite"]/div/div/form/div[3]/div/button[2]')))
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
                raise Exception("Medical_Visist not found")
            row.find_element(By.XPATH, "//a[@title='Delete']").click()
            yes_button = self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/div/div[2]/div/div/div/div/div[4]/button[1]')))
            yes_button.click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.handle_error_popup()
            self.no_data.handle_error_popup()
            raise e
