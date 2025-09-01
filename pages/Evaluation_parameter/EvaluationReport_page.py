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

class EvaluationReportPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Locators.attent)
        self.picture = ScreenshotUtils(driver)
        self.no_data = pop_Message(driver)
        self.no_data = pop_Message(driver)

    def dowload_employeeCriteria(self):
        self.driver.find_element(By.XPATH, '//*[@id="pills-authorities"]/div/div/div/div[1]').click()

    def download_statistic_Doc(self):
        self.driver.find_element(By.XPATH, '//*[@id="pills-authorities"]/div/div/div/div[2]').click()
    
    def download_stat_Achivement(self,min_period, max_period):
        
        self.driver.find_element(By.XPATH, '//*[@id="pills-authorities"]/div/div/div/div[3]').click()

        self.no_data._select_by_enter('//*[@id="periodeRapportEvaluation"]/div/div/form/div[2]/div/div[1]/select-periode-evaluation/div/div[1]/input', min_period)
        self.no_data._select_by_enter('//*[@id="periodeRapportEvaluation"]/div/div/form/div[2]/div/div[2]/select-periode-evaluation/div/div[1]/input', max_period)

        self.driver.find_element(By.XPATH, '//*[@id="periodeRapportEvaluation"]/div/div/form/div[3]/div[2]/div/button').click()