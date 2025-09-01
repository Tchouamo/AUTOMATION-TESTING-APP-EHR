from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from utilities.screenshot_utils import ScreenshotUtils
from locators.locators import Locators
from utilities.no_data_pop_message import pop_Message
from locators.locators import Locators
import time

class CurrencyFormPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Locators.attent)
        self.picture = ScreenshotUtils(driver)
        self.no_data = pop_Message(driver)
        self.no_data = pop_Message(driver)

        #===================Search option==============
        self.code_field = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[1]/input'
        self.code_numerique_field = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[2]/input'
        self.designation_field = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[3]/input'

        #in case no data correspond to the input fielld for the search
        self.search = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[4]/button'

        #===========ADD new Currency Option==============
        self.add_button = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[1]/button'
        self.new_code_field = '//*[@id="devise"]/div/div/form/div[2]/div/div/div[1]/input'
        self.new_designation = '//*[@id="devise"]/div/div/form/div[2]/div/div/div[2]/input'
        self.new_code_numerique = '//*[@id="devise"]/div/div/form/div[2]/div/div/div[3]/input'
        self.monetary_zone = '//*[@id="devise"]/div/div/form/div[2]/div/div/div[4]/input'
        self.new_symbol = '//*[@id="devise"]/div/div/form/div[2]/div/div/div[5]/input'
        self.new_exchange_rates = '//*[@id="devise"]/div/div/form/div[2]/div/div/div[6]/input'
        self.save = '//*[@id="devise"]/div/div/form/div[3]/div/button[2]'
        self.success_popup = '//div[contains(@class,"ng-confirm-title") and contains(text(),"Operation successful")]'
        self.success_ok_button = '//button//span[contains(text(),"OK")]'
        self.save_button = '//button[@class="rc-btn-save"]'
        self.delete_icon = './/a[@title="Delete"]'
        self.delete_confirm_button = '//button[@class="btn btn-red"]'
        self.consult_icon = './/a[@title="Consult"]'
        self.modify_icon = './/a[@title="Modify"]'
        
    def search_currency(self, code="", code_numerique="", designation=""):
        try:
            if not any([code.strip(), code_numerique.strip(), designation.strip()]):
                raise ValueError("At least one search field must be filled.")

            # Fill fields if provided
            if code:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, self.code_field)))
                input.clear()
                input.send_keys(code)
            if code_numerique:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, self.code_numerique_field)))
                input.clear()
                input.send_keys(code_numerique)
            if designation:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, self.designation_field)))
                input.clear()
                input.send_keys(designation)

            self.wait.until(EC.element_to_be_clickable((By.XPATH, self.search))).click()
        except:
            self.no_data.check_and_handle_popup()

    def set_default_currency(self, code):
        try:
            row = self.no_data._find_row(code)
            if not row:
                self.picture.take_screenshot("currency_not_found")
                return False

            # Locate the checkbox input inside the row
            checkbox = row.find_element(By.XPATH, './/input[@type="checkbox"]')

            # Check if it is not already selected and not disabled
            is_selected = checkbox.is_selected()
            is_disabled = checkbox.get_attribute("disabled") is not None

            if not is_selected and not is_disabled:
                # Click the label to toggle it (safer than clicking input directly)
                label = row.find_element(By.XPATH, './/label[contains(@class, "switch")]')
                self.driver.execute_script("arguments[0].scrollIntoView(true);", label)
                label.click()

                # Confirm the action
                yes_button = self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/div/div[2]/div/div/div/div/div[4]/button[1]')))
                yes_button.click()
                self.no_data.close_success_popup_if_visible
                return True

            # Already set or cannot toggle
            self.picture.take_screenshot(f"{code}_already_default_or_disabled")

        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e


    def consult_currency(self, code):
        try:
            row = self.no_data._find_row(code)
            if not row:
                self.picture.take_screenshot("consult_currency_not_found")
                return False
            row.find_element(By.XPATH, './/a[@title="Consult"]').click()
            self.picture.take_screenshot(f"{code}_consult_view")
            wait = WebDriverWait(self.driver, Locators.attent)
            close_button = wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="devise"]/div/div/form/div[3]/div/button')))
            close_button.click()
            return True
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e

    def modify_currency(self, code='', new_designation='', new_numerique='', new_zone='', new_symbol='', new_rate=''):
        try:
            row = self.no_data._find_row(code)
            if not row:
                raise Exception(f"{code} not found.")

            row.find_element(By.XPATH, './/a[@title="Modify"]').click()
            if code:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="devise"]/div/div/form/div[2]/div/div/div[1]/input')))
                input.clear()
                input.send_keys(code)
            if new_designation:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="devise"]/div/div/form/div[2]/div/div/div[2]/input')))
                input.clear()
                input.send_keys(new_designation)
            if new_numerique:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="code_numerique_devise"]')))
                input.clear()
                input.send_keys(new_numerique)
            if new_zone:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="devise"]/div/div/form/div[2]/div/div/div[4]/input')))
                input.clear()
                input.send_keys(new_zone)
            if new_symbol:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="devise"]/div/div/form/div[2]/div/div/div[5]/input')))
                input.clear()
                input.send_keys(new_symbol)
            if new_rate:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="devise"]/div/div/form/div[2]/div/div/div[6]/input')))
                input.clear()
                input.send_keys(str(new_rate))

            self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="devise"]/div/div/form/div[3]/div/button[2]'))).click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e

    def delete_currency(self, code):
        try:
            row = self.no_data._find_row(code)
            if not row:
                raise Exception("Expense not found")
            row.find_element(By.CSS_SELECTOR, Locators.delete_icon).click()
            yes_btn = self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, Locators.delete_confirm_button)))
            yes_btn.click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e

    def add_currency(self, code, designation, code_numerique, zone_monetary, symbol, exchange_rate):    
        try:
            self.wait.until(EC.element_to_be_clickable((By.XPATH, self.add_button))).click()
            self.wait.until(EC.presence_of_element_located((By.XPATH, self.new_code_field))).send_keys(code)
            self.wait.until(EC.presence_of_element_located((By.XPATH, self.new_designation))).send_keys(designation)
            self.wait.until(EC.presence_of_element_located((By.XPATH, self.new_code_numerique))).send_keys(code_numerique)
            self.wait.until(EC.presence_of_element_located((By.XPATH, self.monetary_zone))).send_keys(zone_monetary)
            self.wait.until(EC.presence_of_element_located((By.XPATH, self.new_symbol))).send_keys(symbol)
            self.wait.until(EC.presence_of_element_located((By.XPATH, self.new_exchange_rates))).send_keys(exchange_rate)
            save_button = self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="devise"]/div/div/form/div[3]/div/button[2]')))
            save_button.click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e
