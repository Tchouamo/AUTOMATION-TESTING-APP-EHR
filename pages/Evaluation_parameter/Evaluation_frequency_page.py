from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from utilities.screenshot_utils import ScreenshotUtils
from utilities.no_data_pop_message import pop_Message
from locators.locators import Locators
import time

class EvaluationFrequencyPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Locators.attent)
        self.picture = ScreenshotUtils(driver)
        self.no_data = pop_Message(driver)
        self.consult_icon = './/a[@title="Consult"]'
        self.modify_icon = './/a[@title="Modify"]'

        self.add_button = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[1]/button'
        self.search_button = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[3]/button'

        self.code_field = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/form/div/div[1]/input'
        self.heading_field = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/form/div/div[2]/input'
        self.markupRate_field = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/form/div/div[4]/input'
        self.save_button = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[3]/div/button[3]'

        #search 
        self.code_input = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[1]/input'
        self.designation_input = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[2]/input'

    def consult(self, target_id):
        try:
            row = self.no_data._find_row(target_id)
            if not row:
                raise Exception("Row not found")
            row.find_element(By.XPATH, f"//tr[.//td[contains(., '{target_id}')]]//a[@title='Consult']").click()
            self.picture.take_screenshot(f"{target_id}_consult")
            self.scroll_to_bottom()
            close_button = self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[3]/div/button')))
            close_button.click()
        except Exception as e:
            self.no_data.check_and_handle_popup()
        
    def search(self, code="", designation=""):
        try:
            if code:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, self.code_input)))
                input.clear()
                input.send_keys(code)
            if designation:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, self.designation_input)))
                input.clear()
                input.send_keys(designation)

            self.driver.find_element(By.XPATH, self.search_button).click()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            raise e

    def add(self, code, heading, markupRate, type_value):
        try:
            self.wait.until(EC.element_to_be_clickable((By.XPATH, self.add_button))).click()
            self.wait.until(EC.presence_of_element_located((By.XPATH, self.code_field))).send_keys(code)
            self.wait.until(EC.presence_of_element_located((By.XPATH, self.heading_field))).send_keys(heading)
            self.wait.until(EC.presence_of_element_located((By.XPATH, self.markupRate_field))).send_keys(markupRate)
            self.no_data._select_by_enter('/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/form/div/div[5]/enum-select/div/div[1]/input', type_value)
            self.scroll_to_bottom()
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[3]/div/button[2]'))).click()
            self.no_data.close_success_popup_if_visible()
        except:   
            self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/div/div[2]/div/div/div/div/div[4]/button'))).click()
            self.no_data.scroll_to_bottom()
            self.driver.find_element(By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[3]/div/button[1]').click()

    def modify(self, target_id="", markeUp="", heading=""):
        try:
            row = self.no_data._find_row(target_id)
            if not row:
                raise Exception("Class not found")
            row.find_element(By.XPATH, f"//tr[.//td[contains(., '{target_id}')]]//a[@title='Modify']").click()
            # Code
            if markeUp:
                input = self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/form/div/div[4]/input')))
                input.clear()
                input.send_keys(markeUp)

            # Code Groupe
            if heading:
                input = self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/form/div/div[2]/input')))
                input.clear()
                input.send_keys(heading)

            self.scroll_to_bottom()
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[3]/div/button'))).click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e
        
    def scroll_to_bottom(self, pause_time=0.5):
        """Scrolls until the end of the page."""
        last_height = self.driver.execute_script("return document.body.scrollHeight")

        while True:
            # Scroll down
            self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(pause_time)

            # New scroll height
            new_height = self.driver.execute_script("return document.body.scrollHeight")

            if new_height == last_height:
                break
            last_height = new_height