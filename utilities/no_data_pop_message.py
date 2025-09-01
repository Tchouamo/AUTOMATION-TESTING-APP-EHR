from xml.dom.minidom import Element
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import StaleElementReferenceException
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.keys import Keys
from utilities.screenshot_utils import ScreenshotUtils
from locators.locators import Locators
import time

class pop_Message:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Locators.attent)
        self.next_page_button = '//li[contains(@class, "pagination-next")]/a'
        self.popup_class = 'ng-confirm-box'  # Class used for popups
        self.picture = ScreenshotUtils(driver)
        self.table_rows = '//table/tbody/tr'

    def check_and_handle_popup(self):
        try:
            # Wait for the specific popup with "No data available" message
            popup_xpath = "//div[contains(@class, 'ng-confirm-box')]//div[@class='ng-scope' and contains(text(), 'No data available')]/ancestor::div[contains(@class, 'ng-confirm-box')]"
            popup = self.wait.until(EC.visibility_of_element_located((By.XPATH, popup_xpath)))

            # Get the popup message text
            message_element = popup.find_element(By.XPATH, ".//div[@class='ng-scope' and contains(text(), 'No data available')]")
            popup_text = message_element.text.strip()

            # Click the OK button
            ok_button = popup.find_element(By.XPATH, ".//button[.//span[text()='OK']]")
            ok_button.click()
        except TimeoutException:
            return None


    def _find_row(self, code):
        try:
            # XPath to find row where the first td contains the specified code
            xpath = f"//table//tbody//tr[td[1]//text()[normalize-space()='{code}']]"
            
            # Wait for the element to be present (optional but recommended)
            row = self.wait.until(EC.element_to_be_clickable((By.XPATH, xpath)))
            return row
        
        except TimeoutException:
            print(f"Row with code '{code}' not found")
            return None
        except Exception as e:
            print(f"Error finding row with code {code}: {e}")
            return None
        
        
    def scroll_to_bottom(self):
        try:
            self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        except Exception as e:
            print(f"[ERROR] Failed to scroll to bottom: {e}")
    def scroll_to_top(self):
        try:
            self.driver.execute_script("window.scrollTo(0, 0);")  
        except Exception as e:
            print(f"[ERROR] Failed to scroll to top: {e}")

    def _select_bool_dropdown(self, path_attr, input: str):
        dropdown = self.driver.find_element(By.XPATH, path_attr)
        dropdown.click()
        options = self.driver.find_elements(By.CLASS_NAME, "ui-select-choices-row")
        
        # Normalize input (case insensitive)
        answer = input.strip().lower()

        if answer == "yes":
            options[0].click()  # Click first option
        elif answer == "no":
            options[1].click()  # Click second option
        else:
            raise ValueError("Answer must be 'yes' or 'no'")


    def _select_by_enter(self, xpath, text):
        dropdown = self.wait.until(EC.presence_of_element_located((By.XPATH, xpath)))
        dropdown.click()
        dropdown.send_keys(text)
        dropdown.send_keys(Keys.ENTER)

    def _select_by_enter_one_text(self, xpath, text):
        state_input = self.wait.until(EC.presence_of_element_located((By.XPATH, xpath)))
        state_input.click()
        state_input.send_keys(text[0])
        state_input.send_keys(Keys.ENTER)
        
    def handle_error_popup(self):
        self.check_and_handle_popup()
        # popup = self.wait.until(
        #     EC.any_of(
        #         EC.visibility_of_element_located((By.XPATH, "//div[contains(@class, 'ng-confirm-box') and contains(., 'Operation failed')]")),
        #         EC.visibility_of_element_located((By.XPATH, "//div[contains(@class, 'ng-confirm-box') and contains(., 'ERROR')]"))
        #     )
        # )

        first_button = self.wait.until(
            EC.any_of(
                EC.element_to_be_clickable((By.CLASS_NAME, "ng-confirm-btn-text")),
                EC.element_to_be_clickable((By.XPATH, "/html/body/div[2]/div[2]/div/div/div/div/div[4]/button")),
                EC.element_to_be_clickable((By.XPATH, "//button[text()='ok' or text()='close' or text()='CLOSE']"))
            ))
        
        first_button.click()
        second_button = self.wait.until(
            EC.any_of(
                EC.element_to_be_clickable((By.CLASS_NAME, "close")),
                EC.element_to_be_clickable((By.XPATH, "//button[text()='Cancel']")),
                EC.element_to_be_clickable((By.XPATH, '//*[@id="fonction"]/div/div/form/div[3]/div/button[1]'))
                ))
        second_button.click()


    def close_success_popup_if_visible(self):
        self.check_and_handle_popup()
        # popup = self.wait.until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class, 'ng-confirm-box') and contains(., 'Operation successful')]")))
        ok_button = self.wait.until(EC.visibility_of_element_located((By.XPATH, "//button[span[text()='OK']]")))
        ok_button.click()
        print("[Second Close] Clicked close button")
        try:
            self.wait.until(EC.element_to_be_clickable((By.XPATH, "//button[text()='Cancel']"))).click()
        except:
            print('Form did not persist')
