from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from utilities.screenshot_utils import ScreenshotUtils
from utilities.no_data_pop_message import pop_Message
from locators.locators import Locators
import time


class PlaningFormationPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Locators.attent)
        self.no_data = pop_Message(driver)
        self.picture = ScreenshotUtils(driver)

    def see_PlanningFormation(self):
        self.picture.take_screenshot("Planning_Formation_Page")