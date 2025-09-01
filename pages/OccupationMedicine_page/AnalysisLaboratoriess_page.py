from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from utilities.screenshot_utils import ScreenshotUtils
from utilities.no_data_pop_message import pop_Message
from locators.locators import Locators
import time

class AnalysisLaboratoriesPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Locators.attent)
        self.picture = ScreenshotUtils(driver)
        self.no_data = pop_Message(driver)            

    def search(self, label='', city=''):
        try:
            if label:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[1]/input')))
                input.clear()
                input.send_keys(label)
            if city:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[2]/input')))
                input.clear()
                input.send_keys()
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[3]/button'))).click()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            raise e

    def add(self, label, location, country, region, city, Contact_country, Contact_city, Contact_address, Contact_portable, Contact_mail):
        try:
            self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[1]/button'))).click()
            try:
                self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div[3]/div/form/div[1]/div[1]/input'))).send_keys(label)
                self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div[3]/div/form/div[1]/div[2]/input'))).send_keys(location)
                self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div[3]/div/form/div[2]/div[1]/input'))).send_keys(country)
                self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div[3]/div/form/div[2]/div[2]/input'))).send_keys(region)
                self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div[3]/div/form/div[2]/div[3]/input'))).send_keys(city)
            except:
                return False
            try:
                self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div[1]/ul/li[2]/a'))).click()
                self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div[3]/div/table-contact/div/div[1]/button'))).click()
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="contact"]/div/div/form/div[2]/div/div/div[1]/input'))).send_keys(Contact_country)
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="contact"]/div/div/form/div[2]/div/div/div[2]/input'))).send_keys(Contact_city)
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="contact"]/div/div/form/div[2]/div/div/div[3]/input'))).send_keys(Contact_address)
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="contact"]/div/div/form/div[2]/div/div/div[4]/input'))).send_keys(Contact_portable)
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="contact"]/div/div/form/div[2]/div/div/div[5]/input'))).send_keys(Contact_mail)
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="contact"]/div/div/form/div[3]/div/button[2]'))).click()
            except:
                return False
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div[4]/div[2]/div/button'))).click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.handle_error_popup()
            raise e

    def consult(self, libelle):
        try:
            row = self.no_data._find_row(libelle)
            if not row:
                raise Exception("Laboratory not found")
            row.find_element(By.CLASS_NAME, "fa-info-circle").click()
            time.sleep(Locators.attent)
            self.picture.take_screenshot(f"{libelle}_laboratoire")
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div[1]/ul/li[2]/a'))).click()
            time.sleep(Locators.attent)
            self.picture.take_screenshot(f"{libelle}_contact")
            close_button = self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div[4]/div[1]/div/button')))
            close_button.click()
        except Exception as e:
            self.no_data.handle_error_popup()
            raise e

    def modify(self, libelle='', label='', location='', country='', region='', city='', Contact_country='', Contact_city='', Contact_address='', portable='', email=''):
        try:
            row = self.no_data._find_row(libelle)
            if not row:
                raise Exception("Laboratory not found")
            row.find_element(By.CLASS_NAME, "fa-edit").click()
            try:
                if label:
                    input=self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div[3]/div/form/div[1]/div[1]/input')))
                    input.clear()
                    input.send_keys(label)
                if location:
                    input=self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div[3]/div/form/div[1]/div[2]/input')))
                    input.clear()
                    input.send_keys(location)
                if country:
                    input=self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div[3]/div/form/div[2]/div[1]/input')))
                    input.clear()
                    input.send_keys(country)
                if region:
                    input=self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div[3]/div/form/div[2]/div[2]/input')))
                    input.clear()
                    input.send_keys(region)
                if city:
                    input=self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div[3]/div/form/div[2]/div[3]/input')))
                    input.clear()
                    input.send_keys(city)
            except:
                return False
            try:
                if country:
                    self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div[1]/ul/li[2]/a'))).click()
                    self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div[3]/div/table-contact/div/div[1]/button'))).click()
                    self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="contact"]/div/div/form/div[2]/div/div/div[1]/input'))).send_keys(Contact_country)
                    self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="contact"]/div/div/form/div[2]/div/div/div[2]/input'))).send_keys(Contact_city)
                    self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="contact"]/div/div/form/div[2]/div/div/div[3]/input'))).send_keys(Contact_address)
                    self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="contact"]/div/div/form/div[2]/div/div/div[4]/input'))).send_keys(portable)
                    self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="contact"]/div/div/form/div[2]/div/div/div[5]/input'))).send_keys(email)
                    self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="contact"]/div/div/form/div[3]/div/button[2]'))).click()
            except:
                return False
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div[4]/div[2]/div/button'))).click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.handle_error_popup()
            raise e

    def delete(self, libelle):
        try:
            row = self.no_data._find_row(libelle)
            if not row:
                raise Exception("Laboratory not found")
            row.find_element(By.CLASS_NAME, "fa-trash").click()
            yes_button = self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/div/div[2]/div/div/div/div/div[4]/button[1]')))
            yes_button.click()
            self.no_data.check_and_handle_popup()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e
