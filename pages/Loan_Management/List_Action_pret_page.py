from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from utilities.screenshot_utils import ScreenshotUtils
from utilities.no_data_pop_message import pop_Message
from locators.locators import Locators
import time

class LoanActionPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Locators.attent)
        self.picture = ScreenshotUtils(driver)
        self.no_data = pop_Message(driver)

        # Search Fields
        self.code_ready_field = '//input[@ng-model="vm.filters[0].value"]'
        self.employee_select_field = '//select-employe[@ng-model="vm.filters[1].value"]'
        self.search_button = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[4]/button'


    def search_action(self, code_ready="", employee_name=""):
        try:
            if not any([code_ready.strip(), employee_name.strip()]):
                raise ValueError("At least one search field must be filled.")

            if code_ready:
                code_input = self.driver.find_element(By.XPATH, self.code_ready_field)
                code_input.clear()
                code_input.send_keys(code_ready)

            # Employee field might require special handling
            if employee_name:
                self.no_data._select_by_enter('/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[2]/select-employe/div/div[1]/input', employee_name)

            self.driver.find_element(By.XPATH, self.search_button).click()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            raise e

    def consult_loan_action(self, code):
        try:
            row = self.no_data._find_row(code)
            if not row:
                self.picture.take_screenshot("row_found")
                return False
            row.find_element(By.XPATH, './/td[@title="Consult"]//i[contains(@class, "fa-file-text-o")]').click()
            
            self.picture.take_screenshot(f"{code}_consult")
            wait = WebDriverWait(self.driver, Locators.attent)
            close_button = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, 'close')))
            close_button.click()
            return True
        except Exception as e:
            self.no_data.handle_error_popup()
            raise e

    def export_loan_actions(self):
        try:
            self.driver.find_element(By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div[1]/button').click()
              # wait for export to trigger
            self.picture.take_screenshot("export_loan_actions_success")
        except Exception as e:
            raise e
