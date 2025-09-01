from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from locators.locators import Locators
from selenium.webdriver.support import expected_conditions as EC

class img_view_profile_page():
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Locators.attent)
        self.Informatios_Personelles = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[1]/ul/li[1]/a'
        self.Informatios_Professionelles = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[1]/ul/li[2]/a'
        self.Contract = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[1]/ul/li[3]/a'
        self.curriculum_Vitae = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[1]/ul/li[4]/a'
        self.Managers = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[1]/ul/li[5]/a'
        self.Historique = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[1]/ul/li[6]/a'
        self.Evaluation = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[1]/ul/li[7]/a'
        self.Compte_Employe = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/form/div[2]/div[1]/ul/li[8]/a'
        self.Close = '/html/body/ui-view/div[2]/main/div/ui-view/ui-view/div/div/button'
    
    def click_Informatios_Personelles(self):
        element = self.wait.until(EC.presence_of_element_located((By.XPATH, self.Informatios_Personelles)))
        element.click()

    def click_Informatios_Professionelles(self):
        element = self.wait.until(EC.presence_of_element_located((By.XPATH, self.Informatios_Professionelles)))
        element.click()

    def click_Contract(self):
        element = self.wait.until(EC.presence_of_element_located((By.XPATH, self.Contract)))
        element.click()
        
    def click_curriculum_Vitae(self):
        element = self.wait.until(EC.presence_of_element_located((By.XPATH, self.curriculum_Vitae)))
        element.click()
    
    def click_Managers(self):
        element = self.wait.until(EC.presence_of_element_located((By.XPATH, self.Managers)))
        element.click()

    def click_Historique(self):
        element = self.wait.until(EC.presence_of_element_located((By.XPATH, self.Historique)))
        element.click()

    def click_Evaluation(self):
        element = self.wait.until(EC.presence_of_element_located((By.XPATH, self.Evaluation)))
        element.click()

    def click_Compte_Employe(self):
        element = self.wait.until(EC.presence_of_element_located((By.XPATH, self.Compte_Employe)))
        element.click()

    def click_Close(self):
        element = self.wait.until(EC.presence_of_element_located((By.XPATH, self.Close)))
        element.click()


