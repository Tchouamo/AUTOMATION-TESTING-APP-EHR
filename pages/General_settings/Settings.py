from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from utilities.no_data_pop_message import pop_Message
from locators.locators import Locators
from selenium.common.exceptions import TimeoutException
from utilities.screenshot_utils import ScreenshotUtils
import time

class SettingFormPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Locators.attent)
        self.picture = ScreenshotUtils(driver)
        self.no_data = pop_Message(driver)

        #Inside general_setting
        self.gen_set_set_button = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div[1]/ul/li[1]/a'
        self.gen_set_notif_set_button = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div[1]/ul/li[2]/a'

        # Inside gen_set_set_button
        self.node_type = '//*[@id="pills-authorities"]/div/div/div/div[1]'
        self.ftp_server = '//*[@id="pills-authorities"]/div/div/div/div[2]'
        self.deadline = '//*[@id="pills-authorities"]/div/div/div/div[3]'
        self.dashboard_set = '//*[@id="pills-authorities"]/div/div/div/div[4]'
        self.working_day = '//*[@id="pills-authorities"]/div/div/div/div[5]'
        self.set_loan = '//*[@id="pills-authorities"]/div/div/div/div[6]' 
        self.magnetic_dipes = '//*[@id="pills-authorities"]/div/div/div/div[7]'

        # Inside node_type
        self.node_type_code_city_location_field = '//*[@id="CodeTypeNoeud"]/div/div/form/div[2]/div/div/div[2]/input'
        self.agency_node_type_code_field = '//*[@id="CodeTypeNoeud"]/div/div/form/div[2]/div/div/div[1]/input'

        # Inside ftp_server
        self.host_field = '//*[@id="FtpServer"]/div/div/form/div[2]/div/div/div[1]/input'
        self.port_field = '//*[@id="FtpServer"]/div/div/form/div[2]/div/div/div[2]/input'
        self.user_field = '//*[@id="FtpServer"]/div/div/form/div[2]/div/div/div[3]/input'
        self.ftp_password_field = '//*[@id="FtpServer"]/div/div/form/div[2]/div/div/div[4]/input'

        # Inside deadline 
        # standards and objectives documents
        self.stand_send_validation = '//*[@id="DatesButoiresDoc"]/div/div/form/div[2]/div/div[1]/div[1]/input'
        self.stand_validation_manager = '//*[@id="DatesButoiresDoc"]/div/div/form/div[2]/div/div[1]/div[2]/input'

        # documents of achievements
        self.doc_send_validation = '//*[@id="DatesButoiresDoc"]/div/div/form/div[2]/div/div[2]/div[1]/input'
        self.doc_valid_manager = '//*[@id="DatesButoiresDoc"]/div/div/form/div[2]/div/div[2]/div[2]/input'

        # Inside dashboard_set 
        self.Pas_Age = '//*[@id="PasTrancheAge"]/div/div/form/div[2]/div[1]/div[1]/div[2]/div[1]/input'
        self.Pas_Annees_exp = '//*[@id="PasTrancheAge"]/div/div/form/div[2]/div[1]/div[1]/div[2]/div[2]/input'
        self.Cal_Annee_Exp = '//*[@id="PasTrancheAge"]/div/div/form/div[2]/div[1]/div[1]/div[2]/div[3]/async-enum-select/div/div[1]'

        # Inside working_days 
        self.Heading = '//*[@id="NbreDeJrsDansExercice"]/div/div/form/div[2]/div/div/div[1]/input'
        self.Value = '//*[@id="NbreDeJrsDansExercice"]/div/div/form/div[2]/div/div/div[2]/input'

        # Inside set_loan 
        self.percentage = '//*[@id="PretTemplate"]/div/div/form/div[2]/div/div/div/input'

        # Inside magnetic_dipes
        self.filler = '//*[@id="DipeMagnetic"]/div/div/form/div[2]/div/div/div[6]/input'
        self.nom_feuillets = '//*[@id="DipeMagnetic"]/div/div/form/div[2]/div/div/div[7]/input'

        # Inside gen_set_notif_set_button
        self.sms_server = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div[3]/div/div[1]'
        self.email_server = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div[3]/div/div[2]'
        self.contract_maturity_alert = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div[3]/div/div[3]'
        self.sms_notification_absence = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div[3]/div/div[4]'

        # Inside sms_server
        self.url = '//*[@id="SmsParam"]/div/div/form/div[2]/div/div/div/input'

        # Inside email_server
        self.server = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/ng-include[7]/div/div/div/form/div[2]/div/div/div[1]/input'
        self.port = '//*[@id="EmailParam"]/div/div/form/div[2]/div/div/div[2]/input'
        self.nom_utilisateur = '//*[@id="EmailParam"]/div/div/form/div[2]/div/div/div[3]/input'
        self.passw = '//*[@id="EmailParam"]/div/div/form/div[2]/div/div/div[4]/input'

        # Inside contract_maturity_alert
        self.num_day_alert = '//*[@id="AlertContratTemplate"]/div/div/form/div[2]/div[3]/div/div/div/div[1]/input'
        self.sub_email = '//*[@id="AlertContratTemplate"]/div/div/form/div[2]/div[3]/div/div/div/div[2]/input'
        self.sms_model = '//*[@id="AlertContratTemplate"]/div/div/form/div[2]/div[3]/div/div/div/div[3]/textarea'
        self.email_template = '//*[@id="AlertContratTemplate"]/div/div/form/div[2]/div[3]/div/div/div/div[4]/textarea'
        self.description = '//*[@id="AlertContratTemplate"]/div/div/form/div[2]/div[3]/div/div/div/div[5]/textarea'

        #To close an openwindow inside gen    gen_set_set_button or gen_set_notif_set_button 
        #By class_name
        self.x_button = 'close'
        self.error_field_required = 'ng-binding ng-scope'
        self.alert_of_success = 'ng-confirm-title'
        #Locator By tag_name
        self.success_ok_button = 'button'

    def field_not_entered(self):
        """Check if there is an empty field error and take a screenshot"""
        try:
            # Wait for the field not entered error element to appear
            error_element = self.wait.until(EC.presence_of_element_located((By.CLASS_NAME, self)))
            
            # If the element appears, take screenshot
            if error_element:
                
                self.picture.take_screenshot("Field_Not_Entered_Error")
                print("[Field Not Entered] Empty field error detected - Screenshot taken")
                return True
                
        except TimeoutException:
            # No error element found
            print("[Field Not Entered] No empty field error detected")
            return False
    
    def click_save(self):
        try:
            # Step 1: Click the save/OK button
            save_button = self.wait.until(EC.presence_of_element_located((By.TAG_NAME, self.success_ok_button)))
            save_button.click()

            # Step 2: Wait for success alert
            self.wait.until(EC.presence_of_element_located((By.CLASS_NAME, self.alert_of_success)))

            # Step 3: Take screenshot of success
            self.picture.take_screenshot("save_success")

            # Step 4: Click the confirmation OK button again if needed
            ok_button = self.wait.until(EC.presence_of_element_located((By.TAG_NAME, self.success_ok_button)))
            ok_button.click()

        except TimeoutException:
            self.picture.take_screenshot("save_error")
            raise

    
    def click_x_button(self):
        try:
            self.driver.find_element(By.CLASS_NAME, self.x_button).click()
        except:
            self.picture.take_screenshot("x_button_error")
            raise
    
    # ========== General Setting Section ==========

    def click_general_setting(self):
        self.wait.until(EC.presence_of_element_located((By.TAG_NAME, self.gen_set_set_button))).click()

    def click_node_type(self):
        self.click_general_setting()
        self.wait.until(EC.presence_of_element_located((By.TAG_NAME, self.node_type))).click()

    def click_ftp(self):
        self.click_general_setting()
        self.wait.until(EC.presence_of_element_located((By.TAG_NAME, self.ftp_server))).click()

    def click_deadline(self):
        self.click_general_setting()
        self.wait.until(EC.presence_of_element_located((By.TAG_NAME, self.deadline))).click()

    def click_dashboard_set(self):
        self.click_general_setting()
        self.wait.until(EC.presence_of_element_located((By.TAG_NAME, self.dashboard_set))).click()

    def click_working_day(self):
        self.click_general_setting()
        self.wait.until(EC.presence_of_element_located((By.TAG_NAME, self.working_day))).click()        

    def click_set_loan(self):
        self.click_general_setting()
        self.wait.until(EC.presence_of_element_located((By.TAG_NAME, self.set_loan))).click()

    def click_magnetic_dipes(self):
        self.click_general_setting()
        self.wait.until(EC.presence_of_element_located((By.TAG_NAME, self.magnetic_dipes))).click()


    # ========== Notification Setting Section ==========

    def click_notification_setting(self):
        self.wait.until(EC.presence_of_element_located((By.TAG_NAME, self.gen_set_notif_set_button))).click()

    def click_sms_server(self):
        self.click_notification_setting()
        self.wait.until(EC.presence_of_element_located((By.TAG_NAME, self.sms_server))).click()

    def click_email_server(self):
        self.click_notification_setting()
        self.wait.until(EC.presence_of_element_located((By.TAG_NAME, self.email_server))).click()

    def click_contract_maturity_alert(self):
        self.click_notification_setting()
        self.wait.until(EC.presence_of_element_located((By.TAG_NAME, self.contract_maturity_alert))).click()

    def click_sms_notification_absence(self):
        self.click_notification_setting()
        self.wait.until(EC.presence_of_element_located((By.TAG_NAME, self.sms_notification_absence))).click()

    #==================Save NodeType Code======================#

    def set_node_type(self, field1, field2):
        self.click_node_type()
        self.wait.until(EC.presence_of_element_located((By.XPATH, self.agency_node_type_code_field))).send_keys(field1)
        self.wait.until(EC.presence_of_element_located((By.XPATH, self.node_type_code_city_location_field))).send_keys(field2)
        self.field_not_entered()
        self.click_save()
   
    #==================Save FTP server Setting======================#

    def set_ftp(self, field1, field2, field3, field4):
        self.click_ftp()
        self.wait.until(EC.presence_of_element_located((By.XPATH, self.host_field))).send_keys(field1)
        self.wait.until(EC.presence_of_element_located((By.XPATH, self.port_field))).send_keys(field2)
        self.wait.until(EC.presence_of_element_located((By.XPATH, self.user_field))).send_keys(field3)
        self.wait.until(EC.presence_of_element_located((By.XPATH, self.ftp_password_field))).send_keys(field4)
        self.field_not_entered()
        self.click_save()
    
    #==================Save DEADLINE======================#

    def set_Deadline(self, field1, field2, field3, field4):
        self.click_deadline()
        self.wait.until(EC.presence_of_element_located((By.XPATH, self.stand_send_validation))).send_keys(field1)
        self.wait.until(EC.presence_of_element_located((By.XPATH, self.stand_validation_manager))).send_keys(field2)
        self.wait.until(EC.presence_of_element_located((By.XPATH, self.doc_send_validation))).send_keys(field3)
        self.wait.until(EC.presence_of_element_located((By.XPATH, self.doc_valid_manager))).send_keys(field4)
        self.field_not_entered()
        self.click_save()

    #==================Save DASHBOARD setting======================#

    def set_Deadline(self, field1, field2, field3, field4):
        self.click_deadline()
        self.wait.until(EC.presence_of_element_located((By.XPATH, self.Pas_Age))).send_keys(field1)
        self.wait.until(EC.presence_of_element_located((By.XPATH, self.Pas_Annees_exp))).send_keys(field2)
        self.wait.until(EC.presence_of_element_located((By.XPATH, self.Cal_Annee_Exp))).send_keys(field3)
        self.field_not_entered()
        self.click_save()
        
