from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from utilities.screenshot_utils import ScreenshotUtils
from utilities.no_data_pop_message import pop_Message
from selenium.webdriver.common.keys import Keys
from locators.locators import Locators
import time

class ConfigureCongePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Locators.attent)
        self.picture = ScreenshotUtils(driver)
        self.no_data = pop_Message(driver)

    def search(self, code='', designation=''):
        try:
            if code:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH,'/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[1]/input')))
                input.clear()
                input.send_keys(code)
            if designation:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[2]/input')))
                input.clear()
                input.send_keys(designation)
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[3]/button'))).click()
            self.no_data.check_and_handle_popup()
        except Exception as e:
            raise e

    def add(self, code='', conge_Annuel='', conge_maternite='', designation='', DayAllocation='fixe', numDayGranted='', DelayApp='', color='', paidLeave='', SubstractionWorkingDay='', riseLeaveBulletin='', MaxAllocation=''):
        try:
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[1]/button'))).click()
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="code_typeConge"]'))).send_keys(code)
            if conge_Annuel=='yes':
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="nodeConge"]/div/div/form/div[2]/div/div/div[2]/label[2]/span[2]'))).click()
            if conge_maternite=='yes':
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="nodeConge"]/div/div/form/div[2]/div/div/div[3]/label[2]/span[2]'))).click()
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="nodeConge"]/div/div/form/div[2]/div/div/div[4]/input'))).send_keys(designation)

            self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="nodeConge"]/div/div/form/div[2]/div/div/div[5]/async-enum-select/div/div[1]'))).click()
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="nodeConge"]/div/div/form/div[2]/div/div/div[5]/async-enum-select/div/div[1]/input'))).send_keys(DayAllocation, Keys.ENTER)
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="nodeConge"]/div/div/form/div[2]/div/div/div[6]/input'))).send_keys(numDayGranted)
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="nodeConge"]/div/div/form/div[2]/div/div/div[8]/input'))).send_keys(DelayApp)

            color_input = self.wait.until(EC.presence_of_element_located((By.NAME, "couleur")))
            color_input.clear()
            color_input.send_keys(color)

            if paidLeave=='yes':
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="nodeConge"]/div/div/form/div[2]/div/div/div[10]/label[2]/span[2]'))).click()
            if SubstractionWorkingDay=='yes':
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="nodeConge"]/div/div/form/div[2]/div/div/div[11]/label[2]/span[2]'))).click()
            if riseLeaveBulletin=='yes':
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="nodeConge"]/div/div/form/div[2]/div/div/div[13]/label[2]/span[2]'))).click()
            if MaxAllocation:
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="nodeConge"]/div/div/form/div[2]/div/div/div[12]/label[2]/span[2]'))).click()
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="nodeConge"]/div/div/form/div[2]/div/div/div[14]/input'))).send_keys(MaxAllocation)
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="nodeConge"]/div/div/form/div[3]/div/button[2]'))).click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e

    def consult(self, code):
        try:
            row = self.no_data._find_row(code)
            if not row:
                raise Exception("conges not found")
            row.find_element(By.CSS_SELECTOR, "a[title='Consult'][ng-click*='vm.openDialog']").click()
            self.picture.take_screenshot(f"{code}_consult")
            wait = WebDriverWait(self.driver, Locators.attent)
            close_button = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, 'close')))
            close_button.click()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e

    def modify(self, code='', conge_Annuel='', conge_maternite='', designation='', numDayGranted='', DelayApp='', color='', paidLeave='', SubstractionWorkingDay='', riseLeaveBulletin='', MaxAllocation=''):
        try:
            row = self.no_data._find_row(code)
            if not row:
                raise Exception("conges not found")
            row.find_element(By.CSS_SELECTOR, Locators.modify_icon).click()
            if code:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="code_typeConge"]')))
                input.clear()
                input.send_keys(code)
            if conge_Annuel=='yes':
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="nodeConge"]/div/div/form/div[2]/div/div/div[2]/label[2]/span[2]'))).click()
            if conge_maternite=='yes':
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="nodeConge"]/div/div/form/div[2]/div/div/div[3]/label[2]/span[2]'))).click()
            if designation:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="nodeConge"]/div/div/form/div[2]/div/div/div[4]/input')))
                input.clear()
                input.send_keys(designation)
            if numDayGranted:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="nodeConge"]/div/div/form/div[2]/div/div/div[6]/input')))
                input.clear()
                input.send_keys(numDayGranted)
            if DelayApp:
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="nodeConge"]/div/div/form/div[2]/div/div/div[8]/input')))
                input.clear()
                input.send_keys(DelayApp)
            if color:
                color_input = self.driver.find_element(By.NAME, "couleur")
                color_input.clear()
                color_input.send_keys(color)
            if paidLeave=='yes':
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="nodeConge"]/div/div/form/div[2]/div/div/div[10]/label[2]/span[2]'))).click()
            if SubstractionWorkingDay=='yes':
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="nodeConge"]/div/div/form/div[2]/div/div/div[11]/label[2]/span[2]'))).click()
            if riseLeaveBulletin=='yes':
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="nodeConge"]/div/div/form/div[2]/div/div/div[13]/label[2]/span[2]'))).click()
            if MaxAllocation:
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="nodeConge"]/div/div/form/div[2]/div/div/div[12]/label[2]/span[2]'))).click()
                input=self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="nodeConge"]/div/div/form/div[2]/div/div/div[14]/input')))
                input.clear()
                input.send_keys(MaxAllocation)
            self.self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="nodeConge"]/div/div/form/div[3]/div/button[2]'))).click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e

    def delete(self, code):
        try:
            row = self.no_data._find_row(code)
            if not row:
                raise Exception("conges not found")
            row.find_element(By.CSS_SELECTOR, Locators.delete_icon).click()
            yes_button = self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/div/div[2]/div/div/div/div/div[4]/button[1]')))
            yes_button.click() 
            self.no_data.check_and_handle_popup()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise e
