from selenium.webdriver.support.ui import WebDriverWait
from utilities.screenshot_utils import ScreenshotUtils
from utilities.no_data_pop_message import pop_Message
from locators.locators import Locators

class Planning_DE_congesPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Locators.attent)
        self.picture = ScreenshotUtils(driver)
        self.no_data = pop_Message(driver)

    def see_Planning_DE_Conges_ANNUEL(self):
        
        self.picture.take_screenshot('Planning_DE_Conges')