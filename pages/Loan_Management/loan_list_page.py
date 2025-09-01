from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from utilities.screenshot_utils import ScreenshotUtils
from utilities.no_data_pop_message import pop_Message
from locators.locators import Locators
import time

class LoanRequestPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Locators.attent)
        self.picture = ScreenshotUtils(driver)
        self.no_data = pop_Message(driver)



    def search_loan_requests(self, type_loan="", employee="", status=""):
        try:
            if type_loan:
                self.no_data._select_by_enter('/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[1]/select-type-pret/div/div[1]/input', type_loan)

            if employee:
                self.no_data._select_by_enter('/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[2]/select-employe/div/div[1]/input', employee)

            if status:
                self.no_data._select_by_enter('/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[3]/select', status)

            self.driver.find_element(By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[4]/button').click()
        except:
            time.sleep(Locators.attent) 
            self.no_data.check_and_handle_popup()

    def export_loan_requests(self, code):
        try:
            self.select_checkboxes(code)
            export_btn = self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div[1]/button')))
            export_btn.click()
            
            self.picture.take_screenshot("loan_requests_export_clicked")
            return True
        except Exception as e:
            self.no_data.handle_error_popup()
            raise e

    def consult(self, code):
        try:
            row = self.no_data._find_row(code)
            if not row:
                return False
            row.find_element(By.CSS_SELECTOR, Locators.consult_icon).click()
            
            self.picture.take_screenshot(f"{code}_consult")
            wait = WebDriverWait(self.driver, Locators.attent)
            close_button = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, 'close')))
            close_button.click()
            return True
        except Exception as e:
            self.no_data.handle_error_popup()
            raise e
        
    def select_checkboxes(self, codes=None):
        """
        Selects checkboxes in the table.
        - If codes is None: selects all rows by clicking the header checkbox.
        - If codes is a list of strings: selects only rows whose 'Code' matches.
        """
        if codes is None:
            # Click the 'select all' checkbox in the header
            select_all_checkbox = WebDriverWait(self.driver, Locators.attent).until(
                EC.element_to_be_clickable((By.XPATH, "//th/input[@type='checkbox']"))
            )
            select_all_checkbox.click()
        else:
            for code in codes:
                try:
                    # Find the row with the given Code and click its checkbox
                    checkbox = WebDriverWait(self.driver, Locators.attent).until(
                        EC.element_to_be_clickable((
                            By.XPATH,
                            f"//tr[td/a[text()='{code}']]//input[@type='checkbox']"
                        ))
                    )
                    if not checkbox.is_selected():
                        checkbox.click()
                except TimeoutException:
                    print(f"⚠ Code '{code}' not found in the current page.")
