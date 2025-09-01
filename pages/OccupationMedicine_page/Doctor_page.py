from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.keys import Keys
from utilities.screenshot_utils import ScreenshotUtils
from utilities.no_data_pop_message import pop_Message
from locators.locators import Locators
import time

class DoctorPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Locators.attent)
        self.picture = ScreenshotUtils(driver)
        self.no_data = pop_Message(driver)        

    def search(self, name='', hospital='', specialization=''):
        try:
            if name:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[1]/input')))
                input.clear()
                input.send_keys(name)
            if hospital:
                self.no_data._select_by_enter('/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[2]/select-hopitaux/div/div[1]/input', hospital)
            if specialization:
                self.no_data._select_by_enter('/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[3]/select-specialisation/div/div[1]/input', specialization)
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[4]/button'))).click()
            return False
        except Exception as e:
            self.no_data.check_and_handle_popup()
            raise e

    def add(self, titre, hospital, name, firstname, specialization, country, city, address, portable, email):
        try:
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[1]/button'))).click()
            try:
                self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div[3]/div/form/div[1]/div[1]/input'))).send_keys(titre)
                self.no_data._select_by_enter('/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div[3]/div/form/div[1]/div[2]/select-hopitaux/div/div[1]/input', hospital)
                self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div[3]/div/form/div[2]/div[1]/input'))).send_keys(name)
                self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div[3]/div/form/div[2]/div[2]/input'))).send_keys(firstname)
                self.no_data._select_by_enter('/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div[3]/div/form/div[2]/div[3]/select-specialisation/div/div[1]/input', specialization)
            except:
                return False
            try:
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div[1]/ul/li[2]/a'))).click()
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div[3]/div/table-contact/div/div[1]/button'))).click()
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="contact"]/div/div/form/div[2]/div/div/div[1]/input'))).send_keys(country)
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="contact"]/div/div/form/div[2]/div/div/div[2]/input'))).send_keys(city)
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="contact"]/div/div/form/div[2]/div/div/div[3]/input'))).send_keys(address)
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

    def click_actions(self, phone_number, action="modify"):
        table = self.wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "table.table-responsive-sm tbody")))
        rows = table.find_elements(By.TAG_NAME, "tr")

        for row in rows:
            cols = row.find_elements(By.TAG_NAME, "td")
            if len(cols) > 3:  # ensure row has phone column
                phone = cols[3].text.strip()
                if phone == phone_number:
                    # Found the matching row
                    if action.lower() == "consult":
                        row.find_element(By.CLASS_NAME, "fa-info-circle").click()
                    elif action.lower() == "modify":
                        row.find_element(By.XPATH, "//a[@title='Modify']").click()
                    elif action.lower() == "delete":
                        row.find_element(By.CLASS_NAME, "fa-trash").click()
                    else:
                        raise ValueError("Action must be 'consult', 'modify', or 'delete'")
                    return  # Exit after clicking

    def consult(self, phone):
        try:
            self.click_actions(phone_number=phone, action="consult")
            self.picture.take_screenshot(f"{phone}_medecin")
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div[1]/ul/li[2]/a'))).click()
            self.picture.take_screenshot(f"{phone}_contact")
            close_button = self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div[4]/div[1]/div/button')))
            close_button.click()
        except Exception as e:
            self.no_data.handle_error_popup()
            raise e

    def modify(self, phone='', titre='', hospital='', new_name='', firstname='', specialization='', country='', city='', address='', portable='', email=''):
        try:
            self.click_actions(phone_number=phone, action="modify")
            if titre:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div[3]/div/form/div[1]/div[1]/input')))
                input.clear()
                input.send_keys(titre)
            if hospital:
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div[3]/div/form/div[1]/div[2]/select-hopitaux/div/div[1]'))).click()
                self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div[3]/div/form/div[1]/div[2]/select-hopitaux/div/div[1]/input'))).send_keys(hospital, Keys.ENTER)
            if new_name:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div[3]/div/form/div[2]/div[1]/input')))
                input.clear()
                input.send_keys(new_name)
            if firstname:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div[3]/div/form/div[2]/div[2]/input')))
                input.clear()
                input.send_keys(firstname)
            if specialization:
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div[3]/div/form/div[2]/div[3]/select-specialisation/div/div[1]'))).click()
                self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div[3]/div/form/div[2]/div[3]/select-specialisation/div/div[1]/input'))).send_keys(specialization, Keys.ENTER)
            if country:
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div[1]/ul/li[2]/a'))).click()
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div[3]/div/table-contact/div/div[1]/button'))).click()
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="contact"]/div/div/form/div[2]/div/div/div[1]/input'))).send_keys(country)
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="contact"]/div/div/form/div[2]/div/div/div[2]/input'))).send_keys(city)
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="contact"]/div/div/form/div[2]/div/div/div[3]/input'))).send_keys(address)
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="contact"]/div/div/form/div[2]/div/div/div[4]/input'))).send_keys(portable)
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="contact"]/div/div/form/div[2]/div/div/div[5]/input'))).send_keys(email)
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="contact"]/div/div/form/div[3]/div/button[2]'))).click()
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div[4]/div[2]/div/button'))).click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.handle_error_popup()
            raise e

    def delete(self, phone):
        try:
            self.click_actions(phone_number=phone, action="delete")
            yes_button = self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/div/div[2]/div/div/div/div/div[4]/button[1]')))
            yes_button.click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.handle_error_popup()
            raise e
