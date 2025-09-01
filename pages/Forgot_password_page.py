from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.locators import Locators

class Login():
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Locators.attent)
        self.registration = Locators.registration_number
        self.new_password = Locators.New_password_button
        self.go_back = Locators.go_back_to_login_link
        

    def click_new_password_button(self):
        element = self.wait.until(EC.presence_of_element_located((By.CLASS_NAME, self.new_password)))
        element.click()
    
    def enter_employeeID_fields(self, regNum):
        self.wait.until(EC.presence_of_element_located((By.CLASS_NAME, self.registration))).send_keys(regNum)
    
    def click_go_back_link(self):
        element = self.wait.until(EC.presence_of_element_located((By.CLASS_NAME, self.go_back)))
        element.click()
