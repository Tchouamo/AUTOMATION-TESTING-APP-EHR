import os
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from utilities.screenshot_utils import ScreenshotUtils
from utilities.no_data_pop_message import pop_Message
from locators.locators import Locators
from selenium.webdriver.common.keys import Keys
import time

class AccountingEntriesPage:
    def __init__(self, driver):
        self.driver = driver
        self.picture = ScreenshotUtils(driver)
        self.no_data = pop_Message(driver)
        self.wait = WebDriverWait(driver, Locators.attent)
    
    def excelDowlaod(self, year):
        try:
            self.no_data._select_by_enter('/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/div[1]/div/div[2]/div/form/select-periode-paie/div/div[1]/input', year)
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/div[2]/div/div[1]/div/div/span/button'))).click()
        except:
            self.no_data.handle_error_popup()

    def unlDowlaod(self, year):
        try:
            self.no_data._select_by_enter('/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/div[1]/div/div[2]/div/form/select-periode-paie/div/div[1]/input', year)    
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/div[2]/div/div[2]/div/div/span/button'))).click()
        except:
            self.no_data.handle_error_popup()

    def UnlByAgencyDowlaod(self, year):
        try: 
            self.no_data._select_by_enter('/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/div[1]/div/div[2]/div/form/select-periode-paie/div/div[1]/input', year)     
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/div[2]/div/div[3]/div/div/span/button'))).click()
        except:
            self.no_data.handle_error_popup()