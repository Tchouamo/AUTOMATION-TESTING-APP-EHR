from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from utilities.screenshot_utils import ScreenshotUtils
from utilities.no_data_pop_message import pop_Message
from locators.locators import Locators
from selenium.webdriver.common.keys import Keys
import time

class CriterionPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Locators.attent)
        self.picture = ScreenshotUtils(driver)
        self.no_data = pop_Message(driver)

        # Locators
        self.search_button = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[6]/button'

        # Add
        self.add_button = '//button[contains(@class,"rc-btn-add")]'
        self.save_button = '//button[contains(@class,"rc-btn-save")]'

        # Table rows
        self.table_rows = '//table/tbody/tr'
        self.consult_icon = './/a[@title="Consult"]'
        self.modify_icon = './/a[@title="Modify"]'

        #modify
        self.designation_input = "//input[@name='intitule']"
        self.justification_select = "//label[contains(text(), 'Is justification mandatory?')]/following-sibling::bool-select//div[contains(@class,'selectize-input')]"
        self.constraint_select = "//label[contains(text(), 'Constraint')]/following-sibling::bool-select//div[contains(@class,'selectize-input')]"
        self.calculation_function = "//label[contains(text(), 'Calculation function')]/following-sibling::async-enum-select//div[contains(@class,'selectize-input')]"
        self.synthesis_mode = "//label[contains(text(), 'Synthesis calculation mode')]/following-sibling::async-enum-select//div[contains(@class,'selectize-input')]"
        self.insertion_period = "//label[contains(text(), 'Insertion period')]/following-sibling::div[contains(@class,'selectize-input')]"
        self.supporting_nature_dropdown = "//select-nature-jusitificatif//div[contains(@class,'selectize-input')]"
        self.supporting_nature_input = "//select-nature-jusitificatif//input[@type='search']"
        self.supporting_nature_list = "//table//tbody//tr"
        self.add_nature_button = "//button[@translate='Add']"
        self.save_button = "//button[@translate='Save']"
        self.cancel_button = "//button[@translate='Cancel']"


    def search(self, code="", constraint="", is_justif_mandatory="", designation="", period=""):
        try: 

            if code:
                code_input = self.wait.until(EC.presence_of_element_located((By.XPATH, "//input[@ng-model='vm.filters[0].value']")))
                code_input.clear()
                code_input.send_keys(code)

            if constraint:
                self.no_data._select_bool_dropdown('/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[2]/bool-select/div/div[1]/input', constraint)

            # Select Is Justification Mandatory (custom Angular dropdown)
            if is_justif_mandatory:
                self.no_data._select_bool_dropdown('/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[3]/bool-select/div/div[1]/input', is_justif_mandatory)

            if designation:
                designation_input = self.wait.until(EC.presence_of_element_located((By.XPATH, "//input[@ng-model='vm.filters[3].value']")))
                designation_input.clear()
                designation_input.send_keys(designation)

            if period:
                self._select_input('/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[5]/select-periode-evaluation/div/div[1]', period)

            self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[6]/button'))).click()
            return True
        except Exception as e:
            self.no_data.check_and_handle_popup()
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
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e

    def delete(self, code):
        try:
            row = self.no_data._find_row(code)
            if not row:
                raise Exception("criterion not found")
            row.find_element(By.CSS_SELECTOR, '.fa-trash.icon-color-delete').click()
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//button[@class="btn btn-red"]'))).click()
            self.no_data.close_success_popup_if_visible()
            return True
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e

    def add_criterion(self, designation, is_justification_required, is_constraint, calculation_func, synthesis_mode, insertion_period, weight, supporting_natures):
        try:
            self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[1]/button'))).click()

            # Designation
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="indicateur"]/div/div/form/div[2]/div/div[1]/div[1]/input'))).send_keys(designation)

            # Is justification mandatory?
            self.no_data._select_bool_dropdown('//*[@id="indicateur"]/div/div/form/div[2]/div/div[1]/div[2]/bool-select/div/div[1]/input', is_justification_required)

            # Constraint
            self.no_data._select_bool_dropdown('//*[@id="indicateur"]/div/div/form/div[2]/div/div[1]/div[3]/bool-select/div/div[1]/input', is_constraint)

            # Calculation function
            self.no_data._select_by_enter('//*[@id="indicateur"]/div/div/form/div[2]/div/div[1]/div[4]/async-enum-select/div/div[1]/input', calculation_func)

            # Synthesis calculation mode
            self.no_data._select_by_enter('//*[@id="indicateur"]/div/div/form/div[2]/div/div[1]/div[5]/async-enum-select/div/div[1]/input', synthesis_mode)

            # Insertion period
            self.no_data._select_by_enter('//*[@id="indicateur"]/div/div/form/div[2]/div/div[1]/div[6]/select-periode-evaluation/div/div[1]/input', insertion_period)

            # Weight
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="indicateur"]/div/div/form/div[2]/div/div[1]/div[7]/input'))).send_keys(weight)

            # Add supporting natures
            for nature in supporting_natures:
                self.no_data._select_by_enter('//*[@id="indicateur"]/div/div/form/div[2]/div/div[2]/div/table-nature-jusitificatif/div/div/div/div[2]/div[1]/div[1]/select-nature-jusitificatif/div/div[1]/input', nature)
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="indicateur"]/div/div/form/div[2]/div/div[2]/div/table-nature-jusitificatif/div/div/div/div[2]/div[1]/div[2]/button'))).click()
            # Save
            self.no_data.scroll_to_bottom()
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="indicateur"]/div/div/form/div[3]/div/button[2]'))).click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e

    def modify_criterion(self, code, designation=None, is_justification_required=None, constraint=None, calc_function=None, synthesis_mode=None, insertion_period=None, supporting_docs: list[str] = None):
        try:
            self.no_data.scroll_to_top()
            row = self.no_data._find_row(code)
            if not row:
                return False
            row.find_element(By.CSS_SELECTOR, Locators.modify_icon).click()
            # Designation
            if designation:
                input_field = self.driver.find_element(By.XPATH, '//*[@id="indicateur"]/div/div/form/div[2]/div/div[1]/div[1]/input')
                input_field.clear()
                input_field.send_keys(designation)

            # Justification Required (Boolean)
            if is_justification_required is not None:
                self.no_data._select_bool_dropdown('//*[@id="indicateur"]/div/div/form/div[2]/div/div[1]/div[2]/bool-select/div/div[1]', is_justification_required)

            # Constraint (Boolean)
            if constraint is not None:
                self.no_data._select_bool_dropdown('//*[@id="indicateur"]/div/div/form/div[2]/div/div[1]/div[3]/bool-select/div/div[1]', constraint)

            # Calculation Function
            if calc_function:
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="indicateur"]/div/div/form/div[2]/div/div[1]/div[4]/async-enum-select/div/div[1]'))).click()
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="indicateur"]/div/div/form/div[2]/div/div[1]/div[4]/async-enum-select/div/div[1]/input'))).send_keys(calc_function, Keys.ENTER)

            if synthesis_mode:
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="indicateur"]/div/div/form/div[2]/div/div[1]/div[5]/async-enum-select/div/div[1]'))).click()
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="indicateur"]/div/div/form/div[2]/div/div[1]/div[5]/async-enum-select/div/div[1]/input'))).send_keys(synthesis_mode, Keys.ENTER)

            # Insertion Period
            if insertion_period:
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="indicateur"]/div/div/form/div[2]/div/div[1]/div[6]/select-periode-evaluation/div/div[1]'))).click()
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="indicateur"]/div/div/form/div[2]/div/div[1]/div[6]/select-periode-evaluation/div/div[1]/input'))).send_keys(insertion_period, Keys.ENTER)
            # Supporting documents logic
            if supporting_docs:
                for doc in supporting_docs:
                    self.no_data._select_by_enter('//*[@id="indicateur"]/div/div/form/div[2]/div/div[2]/div/table-nature-jusitificatif/div/div/div/div[2]/div[1]/div[1]/select-nature-jusitificatif/div/div[1]/input', doc)
                    self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="indicateur"]/div/div/form/div[2]/div/div[2]/div/table-nature-jusitificatif/div/div/div/div[2]/div[1]/div[2]/button'))).click()
            # Save the form
            self.no_data.scroll_to_bottom()
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="indicateur"]/div/div/form/div[3]/div/button[2]'))).click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e
            

    def _select_input(self, path_attr, option: str):
        dropdown = self.wait.until(EC.presence_of_element_located((By.XPATH, path_attr)))
        dropdown.click()

        options = self.wait.until(
                EC.presence_of_all_elements_located((By.CSS_SELECTOR, "div.option.ui-select-choices-row-inner"))
            )

        for opt in options:
            if opt.text.strip() == option:
                opt.click()
                return True

            print(f"Option '{option}' not found in dropdown.")
            return False
    
    def _select_date(self, path_attr, value: str):
        """
        Select a month from the dropdown
        month_name: French month name (e.g., 'JANVIER', 'FEVRIER', etc.)
        """
        # Click to open the dropdown
        prop_dropdown = self.driver.find_element(By.XPATH, path_attr)
        prop_dropdown.click()
        
        # Wait for dropdown options to be visible
        wait = WebDriverWait(self.driver, 1)
        wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, '.ui-select-choices-row')))
        
        # Find and click the specific month option
        month_option = self.driver.find_element(By.XPATH, f'//div[@title="{value.upper()}"]')
        month_option.click()
            
