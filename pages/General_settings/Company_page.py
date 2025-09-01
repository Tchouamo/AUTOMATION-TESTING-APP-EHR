from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from utilities.no_data_pop_message import pop_Message
from locators.locators import Locators
from selenium.common.exceptions import TimeoutException
from utilities.screenshot_utils import ScreenshotUtils
import time

class CompanyFormPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Locators.attent)
        self.picture = ScreenshotUtils(driver)
        self.no_data = pop_Message(driver)
        
        # Company form field locators
        self.comp_name_field = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/form/div/div[1]/div[2]/input'
        self.comp_sigle_field = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/form/div/div[1]/div[3]/input'
        self.comp_secteur_Activite = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/form/div/div[2]/div[1]/input'
        self.comp_register_num = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/form/div/div[2]/div[2]/input'
        self.comp_numRegistre1 = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/form/div/div[2]/div[3]/input'
        self.comp_numRegistre2 = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/form/div/div[2]/div[4]/input'
        self.comp_country = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/form/div/div[3]/div[1]/select-pays/div/div[1]'
        self.comp_city = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/form/div/div[3]/div[2]/input'
        self.comp_address = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/form/div/div[3]/div[3]/input'
        self.comp_PO_BOX = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/form/div/div[3]/div[4]/input'
        self.comp_telephone = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/form/div/div[4]/div[1]/input'
        self.comp_email = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/form/div/div[4]/div[2]/input'
        self.comp_Fax = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/form/div/div[4]/div[3]/input'
        self.comp_save_button = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[3]/div[2]/button'
        self.comp_close_button = 'rc-btn-cancel button ng-binding'

    # Company Name Field
    def enter_company_name(self, company_name):
        """Enter company name"""
        element = self.wait.until(EC.presence_of_element_located((By.XPATH, self.comp_name_field)))
        element.clear()
        element.send_keys(company_name)

    def clear_company_name(self):
        """Clear company name field"""
        element = self.wait.until(EC.presence_of_element_located((By.XPATH, self.comp_name_field)))
        element.clear()

    # Company Sigle Field
    def enter_company_sigle(self, sigle):
        """Enter company sigle/abbreviation"""
        element = self.wait.until(EC.presence_of_element_located((By.XPATH, self.comp_sigle_field)))
        element.clear()
        element.send_keys(sigle)

    def clear_company_sigle(self):
        """Clear company sigle field"""
        element = self.wait.until(EC.presence_of_element_located((By.XPATH, self.comp_sigle_field)))
        element.clear()

    # Secteur d'Activité Field
    def enter_secteur_activite(self, secteur):
        """Enter sector of activity"""
        element = self.wait.until(EC.presence_of_element_located((By.XPATH, self.comp_secteur_Activite)))
        element.clear()
        element.send_keys(secteur)

    def clear_secteur_activite(self):
        """Clear sector of activity field"""
        element = self.wait.until(EC.presence_of_element_located((By.XPATH, self.comp_secteur_Activite)))
        element.clear()

    # Register Number Field
    def enter_register_number(self, register_num):
        """Enter register number"""
        element = self.wait.until(EC.presence_of_element_located((By.XPATH, self.comp_register_num)))
        element.clear()
        element.send_keys(register_num)

    def clear_register_number(self):
        """Clear register number field"""
        element = self.wait.until(EC.presence_of_element_located((By.XPATH, self.comp_register_num)))
        element.clear()

    # Number Registre 1 Field
    def enter_num_registre1(self, num_registre1):
        """Enter number registre 1"""
        element = self.wait.until(EC.presence_of_element_located((By.XPATH, self.comp_numRegistre1)))
        element.clear()
        element.send_keys(num_registre1)

    def clear_num_registre1(self):
        """Clear number registre 1 field"""
        element = self.wait.until(EC.presence_of_element_located((By.XPATH, self.comp_numRegistre1)))
        element.clear()

    # Number Registre 2 Field
    def enter_num_registre2(self, num_registre2):
        """Enter number registre 2"""
        element = self.wait.until(EC.presence_of_element_located((By.XPATH, self.comp_numRegistre2)))
        element.clear()
        element.send_keys(num_registre2)

    def clear_num_registre2(self):
        """Clear number registre 2 field"""
        element = self.wait.until(EC.presence_of_element_located((By.XPATH, self.comp_numRegistre2)))
        element.clear()

    # Country Field (Dropdown)
    def select_country(self, country_name):
        """Select country from dropdown"""
        element = self.wait.until(EC.presence_of_element_located((By.XPATH, self.comp_country)))
        element.click()
        # Wait for dropdown options to appear and select the country
        # You may need to adjust this based on the dropdown structure
        
        # If it's a select element, you might need to use Select class
        # select = Select(element)
        # select.select_by_visible_text(country_name)

    def click_country_dropdown(self):
        """Click on country dropdown"""
        element = self.wait.until(EC.presence_of_element_located((By.XPATH, self.comp_country)))
        element.click()

    # City Field
    def enter_city(self, city):
        """Enter city"""
        element = self.wait.until(EC.presence_of_element_located((By.XPATH, self.comp_city)))
        element.clear()
        element.send_keys(city)

    def clear_city(self):
        """Clear city field"""
        element = self.wait.until(EC.presence_of_element_located((By.XPATH, self.comp_city)))
        element.clear()

    # Address Field
    def enter_address(self, address):
        """Enter address"""
        element = self.wait.until(EC.presence_of_element_located((By.XPATH, self.comp_address)))
        element.clear()
        element.send_keys(address)

    def clear_address(self):
        """Clear address field"""
        element = self.wait.until(EC.presence_of_element_located((By.XPATH, self.comp_address)))
        element.clear()

    # PO Box Field
    def enter_po_box(self, po_box):
        """Enter PO Box"""
        element = self.wait.until(EC.presence_of_element_located((By.XPATH, self.comp_PO_BOX)))
        element.clear()
        element.send_keys(po_box)

    def clear_po_box(self):
        """Clear PO Box field"""
        element = self.wait.until(EC.presence_of_element_located((By.XPATH, self.comp_PO_BOX)))
        element.clear()

    # Telephone Field
    def enter_telephone(self, telephone):
        """Enter telephone number"""
        element = self.wait.until(EC.presence_of_element_located((By.XPATH, self.comp_telephone)))
        element.clear()
        element.send_keys(telephone)

    def clear_telephone(self):
        """Clear telephone field"""
        element = self.wait.until(EC.presence_of_element_located((By.XPATH, self.comp_telephone)))
        element.clear()

    # Email Field
    def enter_email(self, email):
        """Enter email address"""
        element = self.wait.until(EC.presence_of_element_located((By.XPATH, self.comp_email)))
        element.clear()
        element.send_keys(email)

    def clear_email(self):
        """Clear email field"""
        element = self.wait.until(EC.presence_of_element_located((By.XPATH, self.comp_email)))
        element.clear()

    # Fax Field
    def enter_fax(self, fax):
        """Enter fax number"""
        element = self.wait.until(EC.presence_of_element_located((By.XPATH, self.comp_Fax)))
        element.clear()
        element.send_keys(fax)

    def clear_fax(self):
        """Clear fax field"""
        element = self.wait.until(EC.presence_of_element_located((By.XPATH, self.comp_Fax)))
        element.clear()

    # Save Button
    def click_save_button(self):
        """Click save button"""
        element = self.wait.until(EC.presence_of_element_located((By.XPATH, self.comp_save_button)))
        element.click()
        
        try:
            # Wait for success alert
            success_alert = self.wait.until(EC.presence_of_element_located((By.CLASS_NAME, self.com_alert_success_button)))
            if success_alert:
                
                self.picture.take_screenshot("Company_Save_Success")
                print("[Company Save] Success alert detected - Screenshot taken")
                return True
        except TimeoutException:
            self.picture.take_screenshot("Company_Save_Failed")
            print("[Company Save] No success alert detected")
            return False

    # Close Button
    def click_close_button(self):
        """Click close button"""
        element = self.wait.until(EC.presence_of_element_located((By.CLASS_NAME, self.comp_close_button)))
        element.click()

    # Success Alert Button
    def click_success_alert_button(self):
        """Click success alert button"""
        element = self.wait.until(EC.presence_of_element_located((By.CLASS_NAME, self.com_alert_success_button)))
        element.click()