from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from utilities.screenshot_utils import ScreenshotUtils
from utilities.no_data_pop_message import pop_Message
from selenium.webdriver.common.keys import Keys
from locators.locators import Locators
import time

class EmployeesPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Locators.attent)
        self.picture = ScreenshotUtils(driver)
        self.no_data = pop_Message(driver)

    def search_employee(self, employee_id="", cell="", agency="", grade="", function="", at_end_relationship="", name="", first_name=""):
        try:
            self.no_data.scroll_to_top()
            if employee_id:
                emp_input = self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[1]/input')))
                emp_input.clear()
                emp_input.send_keys(employee_id)
            if cell:
                self.no_data._select_by_enter('/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[2]/select-org/div/div[1]/input', cell)
            if agency:
                self.no_data._select_by_enter('/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[3]/select-agence/div/div[1]/input', agency)
            if grade:
                self.no_data._select_by_enter('/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[4]/select-grade/div/div[1]/input', grade)
            if function:
                self.no_data._select_by_enter('/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[5]/select-fonction/div/div[1]/input', function)
            if at_end_relationship:
                self.no_data._select_bool_dropdown('/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[6]/bool-select/div/div[1]/input', at_end_relationship)
            if name:
                name_input = self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[7]/input')))
                name_input.clear()
                name_input.send_keys(name)
            if first_name:
                first_name_input = self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[8]/input')))
                first_name_input.clear()
                first_name_input.send_keys(first_name)
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/fieldset/form/div/div[9]/button'))).click()
        except:
            self.no_data.check_and_handle_popup()

    
    def export(self):
        self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div[2]/table/thead/tr/th[1]/input'))).click()
        self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div[1]/button'))).click()
    
    def add(self, sex, name, first_name, dateBirth, mother_name, place_birth):
        try:
            self.no_data.scroll_to_top()    
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[1]/button'))).click()
        
            self.no_data._select_by_enter('//*[@id="employe"]/div/div/form/div[2]/div/div/div[1]/async-enum-select/div/div[1]/input', sex)
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="employe"]/div/div/form/div[2]/div/div/div[2]/input'))).send_keys(name)
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="employe"]/div/div/form/div[2]/div/div/div[3]/input'))).send_keys(first_name)
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="dateNaissance"]'))).send_keys(dateBirth)
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="nomMere"]'))).send_keys(mother_name)
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="employe"]/div/div/form/div[2]/div/div/div[6]/input'))).send_keys(place_birth)

            self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="employe"]/div/div/form/div[3]/div/button[2]'))).click()
            self.no_data.scroll_to_bottom()
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/button[1]'))).click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            self.no_data.handle_error_popup()
            raise e

    def consult(self, firstname=''):
        try:
            self.click_action(firstname=firstname, action="details")  
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div[2]/table/tbody/tr[1]/td[10]/a'))).click()
            time.sleep(0.1)
            self.picture.take_screenshot(f"{firstname}_consult_Personal Info")
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[1]/ul/li[2]/a'))).click()
            self.picture.take_screenshot(f"{firstname}_consult_Proffesional Info")
            time.sleep(0.1)
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[1]/ul/li[3]/a'))).click()
            self.picture.take_screenshot(f"{firstname}_consult_Contract")
            time.sleep(0.1)
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[1]/ul/li[4]/a'))).click()
            self.picture.take_screenshot(f"{firstname}_consult_CV")
            time.sleep(0.1)
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[1]/ul/li[5]/a'))).click()
            self.picture.take_screenshot(f"{firstname}_consult_Managers")
            time.sleep(0.1)
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[1]/ul/li[6]/a'))).click()
            self.picture.take_screenshot(f"{firstname}_consult_Historique")
            time.sleep(0.1)
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[1]/ul/li[7]/a'))).click()
            self.picture.take_screenshot(f"{firstname}_consult_Evaluation")
            time.sleep(0.1)
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[1]/ul/li[8]/a'))).click()
            self.picture.take_screenshot(f"{firstname}_consult_Bank_Account")
            time.sleep(0.1)
            self.no_data.scroll_to_bottom()
            close_button = self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/button')))
            close_button.click()
        except Exception as e:
            self.no_data.handle_error_popup()
            raise e
        
        
    def add_basic_info(self, firstname='', title='', img_path='', empSex='', country='', BirthCertNumber='', status='',  region='', DoneOn='', FatherName='',
            #Family Situation
                        famName='', famBirthDate='', sex='', type='', certNumber='', 
            #Identification
                       piece='', Piecenumber='', Pieceplace='', delivreLe='', expire='',
            #Contacts
                        emplCountry='', emplcity='', emplAddress='', emplPortable='', emplMail='',
            #Emergency NUmnber
                        emerContactName='', emerCountry='', emerCity='', emerAddress='', emerPortable='', emerMail='', 
            #Social Security
                        SocialSec_Id='', SocialSec_Date='', SocialSec_Place='', SocialSec_Employer='',
            #Casier Jusidiciaire
                        Jud_Esblishment='', MagistrateName='', CFI_established='', JudDate=''
                       ):
        self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div[2]/table/tbody/tr/td[11]/a'))).click()
        try:
            self.no_data._select_by_enter('/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[1]/div/div[1]/div/enum-select/div/div[1]/input', title)
            file_input = self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "input[type='file']")))
            file_input.send_keys(img_path)
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[3]/div[1]/div/div[1]/div/enum-select/div/div[1]'))).click()
            self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[3]/div[1]/div/div[1]/div/enum-select/div/div[1]/input'))).send_keys(empSex, Keys.ENTER)
            self.no_data._select_by_enter('/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[3]/div[1]/div/div[4]/div/select-pays/div/div[1]/input', country)
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="text-input-region"]'))).send_keys(region)
            self.no_data._select_by_enter('/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[3]/div[1]/div/div[6]/div/enum-select/div/div[1]/input', status) 
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="text-numeroActeNaissance"]'))).send_keys(BirthCertNumber)
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="emp-dateActeNaissance"]'))).send_keys(DoneOn)
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="text-input-nomPere"]'))).send_keys(FatherName)

            try:
                #FAmily Situation
                self.no_data.scroll_to_bottom()
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[3]/div[2]/div/infos-personne/div/div/div/div[1]/div/table-enfant/div/div[1]/button'))).click()
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="enfant"]/div/div/div[2]/div/div[1]/div/input'))).send_keys(famName)
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="enfant-dateNaissance"]'))).send_keys(famBirthDate)
                self.no_data._select_by_enter('//*[@id="enfant"]/div/div/div[2]/div/div[2]/div[2]/async-enum-select/div/div[1]/input', sex)
                if type=='child':
                    self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="enfant"]/div/div/div[2]/div/div[2]/div[3]/async-enum-select/div/div[1]'))).click()
                    self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="enfant"]/div/div/div[2]/div/div[2]/div[3]/async-enum-select/div/div[1]'))).click()
                    self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="enfant"]/div/div/div[2]/div/div[2]/div[5]/input'))).send_keys(certNumber)
                else:
                    self.no_data._select_by_enter('//*[@id="enfant"]/div/div/div[2]/div/div[2]/div[3]/async-enum-select/div/div[1]/input', type)
                    self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="enfant"]/div/div/div[2]/div/div[2]/div[4]/input'))).send_keys(certNumber)
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="enfant"]/div/div/div[3]/div[1]/div/button'))).click()
            except Exception as e:
                raise e
            
            try:
                #Identification parts
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[3]/div[2]/div/infos-personne/div/div/ul/li[2]/a'))).click()
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[3]/div[2]/div/infos-personne/div/div/div/div[2]/div/table-piece/div/div[1]/button'))).click()
                self.no_data._select_by_enter('//*[@id="piece"]/div/div/div[2]/div/div/div[1]/select-type-piece/div/div[1]/input', piece)
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="piece"]/div/div/div[2]/div/div/div[2]/input'))).send_keys(Piecenumber)
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="piece"]/div/div/div[2]/div/div/div[3]/input'))).send_keys(Pieceplace)
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="dateDelivrace"]'))).send_keys(delivreLe)
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="dateExpiration"]'))).send_keys(expire)
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="piece"]/div/div/div[3]/div/button[2]'))).click()
            except Exception as e:
                raise e
            
            try:
                #Contacts
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[3]/div[2]/div/infos-personne/div/div/ul/li[3]/a'))).click()
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[3]/div[2]/div/infos-personne/div/div/div/div[3]/div/table-contact/div/div[1]/button'))).click()
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="contact"]/div/div/div[2]/div/div/div[1]/input'))).send_keys(emplCountry)
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="contact"]/div/div/div[2]/div/div/div[2]/input'))).send_keys(emplcity)
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="contact"]/div/div/div[2]/div/div/div[3]/input'))).send_keys(emplAddress)
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="contact"]/div/div/div[2]/div/div/div[4]/input'))).send_keys(emplPortable)
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="contact"]/div/div/div[2]/div/div/div[5]/input'))).send_keys(emplMail)
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="contact"]/div/div/div[3]/div/button[2]'))).click()
            except Exception as e:
                raise e
            
            try:
                #Emergency NUmnber
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[3]/div[2]/div/infos-personne/div/div/ul/li[4]/a'))).click()
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[3]/div[2]/div/infos-personne/div/div/div/div[4]/div/table-contact-urgence/div/div[1]/button'))).click()
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="contactsUrgence"]/div/div/div[2]/div/div/div[1]/div/div/input'))).send_keys(emerContactName)
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="contactsUrgence"]/div/div/div[2]/div/div/div[2]/div/div/input'))).send_keys(emerCountry)
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="contactsUrgence"]/div/div/div[2]/div/div/div[3]/input'))).send_keys(emerCity)
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="contactsUrgence"]/div/div/div[2]/div/div/div[4]/input'))).send_keys(emerAddress)
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="contactsUrgence"]/div/div/div[2]/div/div/div[5]/input'))).send_keys(emerPortable)
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="contactsUrgence"]/div/div/div[2]/div/div/div[6]/input'))).send_keys(emerMail)
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="contactsUrgence"]/div/div/div[3]/div/button[2]'))).click()
            except Exception as e:
                raise e
            
            try:
                #Social Security
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[3]/div[2]/div/infos-personne/div/div/ul/li[5]/a'))).click()
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="matriculeCnps"]'))).send_keys(SocialSec_Id)
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="dateCnps"]'))).send_keys(SocialSec_Date)
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="text-input"]'))).send_keys(SocialSec_Place)
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="employeur"]'))).send_keys(SocialSec_Employer)
            except Exception as e:
                raise e
            
            try:
                #Casier Jusidiciaire
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[3]/div[2]/div/infos-personne/div/div/ul/li[5]/a'))).click()
                self.no_data.scroll_to_bottom()
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="matriculeCnps"]'))).send_keys(Jud_Esblishment)
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="dateCnps"]'))).send_keys(MagistrateName)
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="text-input"]'))).send_keys(CFI_established)
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="employeur"]'))).send_keys(JudDate)
            except Exception as e:
                raise e
            self.no_data.scroll_to_bottom()
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/button[1]'))).click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            try:
                self.wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "ng-confirm-btn-text"))).click()
                self.no_data.scroll_to_bottom()
                self.driver.find_element(By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/button[2]').click()
            except: 
                raise e
        


    def add_professional_info(self, Agency='', hiredDate= '', endDate='', confirmDate='', status='', position=''):
        try:   
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div[2]/table/tbody/tr/td[11]/a'))).click()
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[1]/ul/li[2]/a'))).click()
            self.no_data._select_by_enter('/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[3]/div/div/div/div/div[4]/select-agence/div/div[1]/input', Agency)
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="emp-dateEmbauche"]'))).send_keys(hiredDate)
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="emp-dateFinEmbauche"]'))).send_keys(endDate)
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="emp-dateConfirmation"]'))).send_keys(confirmDate)
            self.no_data._select_by_enter('/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[3]/div/div/div/div/div[11]/enum-select/div/div[1]/input', status)
            self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[3]/div/div/div/div/div[13]/div/input'))).send_keys(position)
            self.no_data.scroll_to_bottom()
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/button[1]'))).click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            try:
                ok_button = self.wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "ng-confirm-btn-text")))
                ok_button.click()
                
                # Try to click close/cancel button
                cancel_button = self.driver.find_element(By.CLASS_NAME, "rc-btn-cancel")
                cancel_button.click()
            except: 
                raise e
    
    def add_contract_info(self, employee_type=''):
        self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div[2]/table/tbody/tr/td[11]/a'))).click()
        try:
            self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[1]/ul/li[3]/a'))).click()
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="emp-nature"]/div/div[1]'))).click()
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="emp-nature"]/div/div[1]/input'))).send_keys(employee_type, Keys.ENTER)
            self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/button[1]'))).click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            try:
                self.wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "ng-confirm-btn-text"))).click()
                try:
                    self.no_data.scroll_to_bottom()
                    self.driver.find_element(By.CLASS_NAME, "rc-btn-cancel").click()
                except:
                    print('close botton clicked')
            except: 
                raise e
        
    def add_CV_info(self, 
                    #Formation
                            title='', level='', Diploma='', equivalence='', training='', filliere='', school='', mention='', startDate='', endDate='',
                    #Experience 
                            company='', phone='', mail='', address='', expStartDate='', expEndDate='', libelle='', description='',
                              
                    #Aptitude Professionel
                            aptName='', aptDetail='',
                    #Language
                            Lan_Language='', talk='', writing='',
                    #Other
                            OtherCode='', Other_Designation=''
                               ):
        self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div[2]/table/tbody/tr/td[11]/a'))).click()
        try:
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[1]/ul/li[4]/a'))).click()

            #Title
            title_input=self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[3]/div/div/infos-cv/div/div/div/div[1]/div/ng-include/div[1]/div/div[1]/input')))
            title_input.clear()
            title_input.send_keys(title)
            #Level
            self.no_data._select_by_enter('/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[3]/div/div/infos-cv/div/div/div/div[1]/div/ng-include/div[1]/div/div[2]/div/select-niveau/div/div[1]/input', level)
            #Diploma
            self.no_data._select_by_enter('/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[3]/div/div/infos-cv/div/div/div/div[1]/div/ng-include/div[1]/div/div[3]/div/select-diplome/div/div[1]/input', Diploma)
            #Equivalence
            self.no_data._select_by_enter('/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[3]/div/div/infos-cv/div/div/div/div[1]/div/ng-include/div[1]/div/div[4]/div/select-equivalence/div/div[1]/input', equivalence)
            #Training
            self.no_data._select_by_enter('/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[3]/div/div/infos-cv/div/div/div/div[1]/div/ng-include/div[1]/div/div[5]/div/select-formation/div/div[1]/input', training)
            #Filliere
            self.no_data._select_by_enter('/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[3]/div/div/infos-cv/div/div/div/div[1]/div/ng-include/div[1]/div/div[6]/div/select-filiere/div/div[1]/input', filliere)
            #School
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="text-input"]'))).send_keys(school)
            #Mention
            self.no_data._select_by_enter('/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[3]/div/div/infos-cv/div/div/div/div[1]/div/ng-include/div[1]/div/div[8]/div/enum-select/div/div[1]/input', mention)
            #StartDate
            self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[3]/div/div/infos-cv/div/div/div/div[1]/div/ng-include/div[1]/div/div[9]/div/input'))).send_keys(startDate)
            #EndDate
            self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="date-input"]'))).send_keys(endDate)
            self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[3]/div/div/infos-cv/div/div/div/div[1]/div/ng-include/div[1]/div/div[11]/div/button'))).click()

            #Experience
            if company:
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[3]/div/div/infos-cv/div/div/ul/li[2]/a'))).click()
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[3]/div/div/infos-cv/div/div/div/div[2]/div/table-experience/div/div[1]/button'))).click()
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="experience"]/div/div/div[2]/div/div[1]/div[1]/input'))).send_keys(company)
                self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[3]/div/div/infos-cv/div/div/div/div[2]/div/table-experience/ng-include/div/div/div/div[2]/div/div[1]/div[2]/input'))).send_keys(phone)
                self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[3]/div/div/infos-cv/div/div/div/div[2]/div/table-experience/ng-include/div/div/div/div[2]/div/div[1]/div[3]/input'))).send_keys(mail)
                self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[3]/div/div/infos-cv/div/div/div/div[2]/div/table-experience/ng-include/div/div/div/div[2]/div/div[1]/div[4]/input'))).send_keys(address)
                self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[3]/div/div/infos-cv/div/div/div/div[2]/div/table-experience/ng-include/div/div/div/div[2]/div/div[1]/div[5]/input'))).send_keys(expStartDate)
                self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[3]/div/div/infos-cv/div/div/div/div[2]/div/table-experience/ng-include/div/div/div/div[2]/div/div[1]/div[6]/input'))).send_keys(expEndDate)
                self.no_data.scroll_to_bottom()
                if libelle:
                    self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="experience"]/div/div/div[2]/div/div[2]/div/div/div[2]/fieldset/div/div[1]/input'))).send_keys(libelle)
                    self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="experience"]/div/div/div[2]/div/div[2]/div/div/div[2]/fieldset/div/div[2]/textarea'))).send_keys(description)
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="experience"]/div/div/div[2]/div/div[2]/div/div/div[2]/fieldset/div/div[3]/button'))).click()
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="experience"]/div/div/div[3]/div/button[1]'))).click()
            
            #Aptitude Professionel
            if aptName:
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[3]/div/div/infos-cv/div/div/ul/li[3]/a'))).click()
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[3]/div/div/infos-cv/div/div/div/div[3]/div/table-aptitude/div/div[1]/button'))).click()
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="aptitude"]/div/div/div[2]/div[1]/div/div[1]/input'))).send_keys(aptName)
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="aptitude"]/div/div/div[2]/div[1]/div/div[2]/textarea'))).send_keys(aptDetail)
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="aptitude"]/div/div/div[2]/div[2]/div/button[1]'))).click()

            #Language
            if Lan_Language:
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[3]/div/div/infos-cv/div/div/ul/li[4]/a'))).click()
                self.no_data._select_by_enter('/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[3]/div/div/infos-cv/div/div/div/div[4]/div/ng-include/div[1]/div[1]/div/select-language/div/div[1]/input', Lan_Language)
                self.no_data._select_by_enter('/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[3]/div/div/infos-cv/div/div/div/div[4]/div/ng-include/div[1]/div[2]/div/enum-select/div/div[1]/input', talk)
                self.no_data._select_by_enter('/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[3]/div/div/infos-cv/div/div/div/div[4]/div/ng-include/div[1]/div[3]/div/enum-select/div/div[1]/input', writing)
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[3]/div/div/infos-cv/div/div/div/div[4]/div/ng-include/div[1]/div[4]/div/span/button'))).click()

            #Other
            if OtherCode:
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[3]/div/div/infos-cv/div/div/ul/li[5]/a'))).click()
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[3]/div/div/infos-cv/div/div/div/div[5]/div/table-autre/div/div[1]/button'))).click()
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="autre"]/div/div/div[2]/div[1]/div/div[1]/input'))).send_keys(OtherCode)
                self.wait.until(EC.presence_of_element_located((By.XPATH, '//*[@id="autre"]/div/div/div[2]/div[1]/div/div[2]/textarea'))).send_keys(Other_Designation)
                self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="autre"]/div/div/div[2]/div[2]/div/button[1]'))).click()

            self.no_data.scroll_to_bottom()
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/button[1]'))).click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            try:
                self.wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "ng-confirm-btn-text"))).click()
                self.no_data.scroll_to_bottom()
                self.driver.find_element(By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/button[2]').click()
            except: 
                raise e
        

    def add_Manager_info(self, manager=''):
        self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div[2]/table/tbody/tr/td[11]/a'))).click()  
        try:        
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[1]/ul/li[5]/a'))).click()
            self.no_data._select_by_enter('/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[3]/div/div[1]/div[1]/div/select-employe/div/div[1]/input', manager)
            self.wait.until(EC.presence_of_element_located((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[3]/div/div[1]/div[2]/button'))).click()
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/button[1]'))).click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            try:
                self.wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "ng-confirm-btn-text"))).click()
                self.no_data.scroll_to_bottom()
                self.driver.find_element(By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/button[2]').click()
            except: 
                raise e
        
    def add_Employee_BankAccount_info(self, device='', AccountNum='', chapter='', key='', suffixe=''):
        self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div[2]/table/tbody/tr/td[11]/a'))).click()
        try:
        # Click modify for the employee
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[1]/ul/li[8]/a'))).click()
            self.click_modify_account_by_type(device)
            
            # Fill the form
            account_num_field = self.wait.until(EC.presence_of_element_located((By.ID, "numeroCompte")))
            account_num_field.clear()
            account_num_field.send_keys(AccountNum)
            
            self.no_data._select_by_enter('//*[@id="comptEmployeDialogue"]/div/div/form/div[2]/div/div/div[2]/select-chapitre/div/div[1]/input', chapter)
            
            key_field = self.wait.until(EC.presence_of_element_located((By.ID, "cle")))
            key_field.clear()
            key_field.send_keys(key)
            
            suffix_field = self.wait.until(EC.presence_of_element_located((By.ID, "suffixe")))
            suffix_field.clear()
            suffix_field.send_keys(suffixe)
            
            # Click save button
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="comptEmployeDialogue"]/div/div/form/div[3]/div/button[1]'))).click()
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/button[1]'))).click()
            self.no_data.close_success_popup_if_visible()
        except Exception as e:
            try:
                self.wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "ng-confirm-btn-text"))).click()
                self.no_data.scroll_to_bottom()
                self.driver.find_element(By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/button[2]').click()
            except: 
                raise e

    def print(self):
        try:
            self.wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/div/div/div[2]/div[2]/table/tbody/tr[1]/td[12]/a'))).click()
            self.no_data.close_success_popup_if_visible()
        except:
            self.no_data.handle_error_popup()

    def click_action(self, firstname, action):
        self.wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, "table.table-responsive-sm tbody tr.ng-scope")))
        rows = self.wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, "table.table-responsive-sm tbody tr.ng-scope")))
        
        for row in rows:
            # Get the 4th column (First name)
            first_name_cell = row.find_elements(By.TAG_NAME, "td")[3].text.strip()

            if first_name_cell == firstname:
                if action == "details":
                    row.find_element(By.CLASS_NAME, "fa-info-circle").click()
                else:
                    print("No action found")

    def click_modify_account_by_type(self, account_type):
        try:
            self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "table.table-responsive-sm")))
        
            rows = self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "table.table-responsive-sm tbody tr.ng-scope")))
            
            for row in rows:
                account_type_cell = row.find_elements(By.CSS_SELECTOR, "td")[3]
                
                if account_type.lower() in account_type_cell.text.strip().lower():
                    modify_buttons = row.find_elements(By.CSS_SELECTOR, "td.action-rc a[title='Modify']")
                    
                    if modify_buttons:
                        modify_button = modify_buttons[0]
                        self.driver.execute_script("arguments[0].scrollIntoView();", modify_button)
                        modify_button.click()
                        return True
            
            raise Exception(f"No account found with type containing '{account_type}'")
            
        except Exception as e:
            raise