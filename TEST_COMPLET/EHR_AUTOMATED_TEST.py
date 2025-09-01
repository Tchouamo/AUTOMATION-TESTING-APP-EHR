import sys
import os
import unittest
from datetime import datetime

import traceback
import time
from selenium import webdriver

# Add the parent directory (project root) to Python path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Page imports
from pages.loginPage import *
from pages.navigation_menu import homePage      
from pages.OccupationMedicine_page.Doctor_page import DoctorPage
from pages.OccupationMedicine_page.AnalysisLaboratoriess_page import AnalysisLaboratoriesPage
from pages.OccupationMedicine_page.Hospitals_page import HostpitalPage
from pages.OccupationMedicine_page.Specializations_pages import SpecializationPage
from pages.OccupationMedicine_page.TypeVisite_page import TypeVisistePage 
from pages.OccupationMedicine_page.MedicalExamination_page import MedicalExaminationPage
from pages.OccupationMedicine_page.MedicalSummoneses_page import MedicalSummonsesPage
from utilities.screenshot_utils import ScreenshotUtils
from pages.navigation_menu import homePage
from pages.General_settings.Company_page import CompanyFormPage
from pages.General_settings.Settings import SettingFormPage
from pages.General_settings.Currencies_page import CurrencyFormPage
from pages.General_settings.function_page import Function_Page
from pages.General_settings.grade_page import GradePage
from pages.General_settings.class_page import Class_pagePage
from pages.General_settings.part_typeID_page import PartTypeIDPage
from pages.General_settings.employeeStatus_page import EmployeeStatusPage
from pages.General_settings.Data_Loading_page import DataLoadingPage
from pages.General_settings.Exercise import ExercisePage
from pages.Evaluation_parameter.Evaluation_frequency_page import EvaluationFrequencyPage 
from pages.Evaluation_parameter.properties_page import properties_Page
from pages.Evaluation_parameter.typeJustification_page import typeJustification_Page
from pages.Evaluation_parameter.automaticType_page import automaticType_Page
from pages.Evaluation_parameter.Nature_Justification_page import natureJustification_Page
from pages.Evaluation_parameter.criterion_page import CriterionPage
from pages.Evaluation_parameter.criteriaFunction_page import CriteriaFunctionPage
from pages.Evaluation_parameter.Smoothing_Agency_page import SmoothingAgency_Page
from pages.Evaluation_parameter.EvaluationReport_page import EvaluationReportPage 
from pages.Job_Management.training_page import trainingPage
from pages.Job_Management.diploma_page import diplomaPage
from pages.Job_Management.tache_page import tachePage
from pages.Job_Management.competences_page import competencePage
from pages.Job_Management.filliere_page import fillierePage
from pages.Personal.Assignment_page import Assignment_Page
from pages.Personal.contract_page import Contract_Page
from pages.Personal.Employees_page import EmployeesPage
from pages.Recruitment.EtapeRecrutement_page import EtapeRecruitmentPage  
from pages.Administration.AdminnistrationProfile_page import AdministratonProfile_Page   
from pages.Administration.Admin_userManagementLevel_page import AdministrationUserManagementLevel_Page
from pages.Administration.Admin_User_user_page import AdministrationUser_User_Page
from pages.Administration.Languages_pages import Languages_Page
from pages.Administration.Country_page import CountryPage
from pages.Accounting.chapter_page import ChapterPage
from pages.Accounting.Agency_Account_page import AgencyLogging_Page
from pages.Accounting.EmployeeAccountType_page import EmployeeAccount_Page 
from pages.Accounting.LiaisonAccounts_page import   LiasonAccount_Page
from pages.Accounting.Logging_topics_page import LoggingTopics_Page
from pages.Accounting.Accounting_entries_page import AccountingEntriesPage
from pages.Loan_Management.type_loan_page import LoanTypePage
from pages.Loan_Management.List_Action_pret_page import LoanActionPage
from pages.Loan_Management.loan_list_page import LoanRequestPage
from pages.Absence_Management.ConfigurationConge_page import ConfigureCongePage
from pages.Absence_Management.PlanningConges_page import Planning_DE_congesPage
from pages.Absence_Management.Planning_CongesValider_page import seePlanningValider
from pages.Sanction_Management.Type_Sanction_page import SanctionTypesPage   
from pages.Sanction_Management.Disciplinary_Node_Type import DisciplinaryNoteTypesPage
from pages.Sanction_Management.Fault import FaultsPage
from pages.Sanction_Management.Sanction_List import SanctionPage 
from pages.Mission_Management.Mission_Config_page import MissionConfigPage
from pages.Mission_Management.Mission_Expenses_page import MissionExpensePage
from pages.Mission_Management.Mission_section_page import MissionSectionPage
from pages.Mission_Management.Planning_Validated_Missions import PlanningValidatedPage
from pages.Training_Management.training_level_page import TrainingLevelPage 
from pages.Training_Management.Training_company_page import TrainingCompanyPage
from pages.Training_Management.Type_Formation_page import TypeFormationPage
from pages.Training_Management.Categorie_formation_page import CategoryFormationPage
from pages.Training_Management.Elements_facturation_page import ElementFacturationnPage
from pages.Training_Management.EvaluationCriteria_page import EvaluationCriteriaPage
from pages.Training_Management.Training_offer_page import TrainingOfferPage
from pages.Training_Management.planning_formation_page import PlaningFormationPage

from utilities.no_data_pop_message import pop_Message

class COMPLETE_TEST_OF_EHR(unittest.TestCase):

    results = []
    @classmethod
    def setUpClass(cls):
        options = webdriver.ChromeOptions() 
        options.add_argument("--disable-extensions") 
        options.add_argument("--disable-gpu") 
        options.add_argument("--no-sandbox") 
        options.add_argument("--disable-dev-shm-usage") 
        options.add_argument("--remote-allow-origins=*") 
        options.add_experimental_option("excludeSwitches", ["enable-automation", "enable-logging"]) 
        cls.driver = webdriver.Chrome(options=options) 
        cls.driver.maximize_window()
        cls.driver.implicitly_wait(Locators.attent)  

        cls.screenshot_util = ScreenshotUtils(cls.driver)
        cls.report_file_html = os.path.join(os.getcwd(), f"test_report.html")
        cls.no_data = pop_Message(cls.driver)

    def run_section(self, section_name, func):
        try:
            self.no_data.check_and_handle_popup()
            func()
            self.results.append((section_name, "SUCCESS", "", None))
            print(f"[{section_name}] SUCCESS")
        except Exception as e:
            screenshot_name = f"{section_name}_error"
            screenshot_path = self.screenshot_util.take_screenshot(screenshot_name)
            self.results.append((section_name, "FAILED", str(e), screenshot_path))
            print(f"[{section_name}] FAILED: {e}")
            

    def test_login_valid(self):
        driver = self.driver
        driver.get("http://172.25.2.63:8079")
        home = homePage(driver)

        def test_login():
            #Login
            Log = Login(driver)
            Log.enter_employeeID_fields("admin01")
            #Log.enter_exercise("2025")
            Log.enter_password("admin0100")
            Log.click_connection_button()

        #GENERAL PARAMETER

#EXERCISE MENU
        def Adding_Exercise():
            home.click_general_setting()
            home.click_excerses()
            exercise = ExercisePage(driver)
            exercise.add_exercise(year='2019', designation='EXERCISE 2021', start_date='01012021', end_date='12312021')
        def Modify_Exercise():
            exercise = ExercisePage(driver)
            exercise.modify_exercise(year='2024', start_date="01012024", end_date="12312024")
        def Delete_Exercise():
            exercise = ExercisePage(driver)
            exercise.delete_exercise("2019")
        def Start_Exercise():
            exercise = ExercisePage(driver)
            exercise.start_exercise("2024")
        def Close_Exercise():
            exercise = ExercisePage(driver)
            exercise.close_exercise("2024")
        def Search_Exercise():
            exercise = ExercisePage(driver)
            exercise.search_exercise(year="2019")
#CURRENCY MENU
        def Adding_Currency():
            home.click_currencies()
            currency = CurrencyFormPage(driver)
            currency.add_currency("CUR1", "DOLLARS TEST", "840", "North America", "$", "1.00")
        def Consult_Currency():
            currency = CurrencyFormPage(driver)
            currency.consult_currency("CUR1")
        def Modify_Currency():
            currency = CurrencyFormPage(driver)
            currency.modify_currency(code_value="CUR1", new_designation="EURO TEST UPDATED", new_numerique="321", new_zone="European Union")
        def Set_Default_Currency():
            currency = CurrencyFormPage(driver)
            currency.set_default_currency("CUR0")
        def Search_Currency():
            currency = CurrencyFormPage(driver)
            currency.search_currency(code="CUR1")
        def Delete_Currency():
            currency = CurrencyFormPage(driver)
            currency.delete_currency("CUR1")        
#FUNCTION MENU
        def Add_Function():
            home.click_general_setting()
            home.click_functions()
            function = Function_Page(driver)
            function.add(code="FUNC001", designation="Function Test 1", parent_func="002", eval_func="Yes") 
        def Search_Function():
            function = Function_Page(driver)
            function.search(code="FUNC00", designation="")
        def Consult_Function():
            function = Function_Page(driver)
            function.consult("FUNC001")
        def Modify_Funcion():
            self.driver.refresh()
            function = Function_Page(driver)
            function.search("FUNC001")
            function.modify(code="FUNC001", designation="Function Edited", parent_func="003")
        def Delete_Function():
            function = Function_Page(driver)    #deletes but the operation failed pop up appears
            function.delete("FUNC001")
#GRADE MENU
        def Add_Grade():
            home.click_general_setting()
            home.click_grade()
            grade = GradePage(driver)
            grade.add_grade(code="GR001", designation="Grade Test 1", rang="1")
        def search_grade():
            grade = GradePage(driver)
            grade.search_grade(code="GR00")
        def Consult_grade():
            grade = GradePage(driver)
            grade.consult_grade("GR001")
        def Modify_grade():
            grade = GradePage(driver)
            grade.modify_grade(code="GR001", new_designation="Updated Grade Test 4", rang="4")
        def delete_grade():
            self.driver.refresh()
            grade = GradePage(driver)
            grade.delete_grade("GR001")
#CLASS MENU
        def Add_class():
            home.click_general_setting()
            home.click_class()
            class_page = Class_pagePage(driver)
            class_page.add("CL001", "G1", "1", "usd", "4000", "Yes", max_salary="4000")
        def Search_Class():
            class_page = Class_pagePage(driver)
            class_page.search(code="CL00")
        def consult_class():
            class_page = Class_pagePage(driver)
            class_page.consult("CL001")
        def modify_class():
            class_page = Class_pagePage(driver)
            class_page.modify(code="CL001", groupe_code="G2", echelon="4", currency="CUR1", gross_sal="4400", enable_max_salary="Yes", gross_sal_max="4900")
        def delete_class():
            self.driver.refresh()
            class_page = Class_pagePage(driver)
            class_page.search('CL001')
            class_page.delete("CL001")
#PART TPE ID
        def Add_part_type_id():
            home.click_general_setting()
            home.click_part_type_ID()
            part_page = PartTypeIDPage(driver)
            part_page.add_part("PT001", "Driver License")
        def search_part_type_id():
            part_page = PartTypeIDPage(driver)
            part_page.search_part(code="PT00")
        def consult_parttype_id():
            part_page = PartTypeIDPage(driver)
            part_page.consult_part("PT001")
        def modify_part_type_id():
            part_page = PartTypeIDPage(driver)
            part_page.modify_part("PT001", "Updated Birth Certificate")   
        def delete_part_type_id():
            part_page = PartTypeIDPage(driver)
            self.driver.refresh()
            part_page.search_part("PT001")
            part_page.delete_part("PT001")
#EMPLOYEE STATUS
        def Add_employee_status():
            home.click_general_setting()
            home.click_employee_status()
            employee_status = EmployeeStatusPage(driver)
            employee_status.add_employee_status("ES001", "Active")
        def search_employee_status():
            employee_status = EmployeeStatusPage(driver)
            employee_status.search_employee_status(code="ES00")    
        def consult_employee_status():
            employee_status = EmployeeStatusPage(driver)
            employee_status.consult_employee_status("ES001")
        def modify_employee_status():
            employee_status = EmployeeStatusPage(driver)
            employee_status.modify_employee_status("ES001", "Terminated - Updated")  
        def delete_employee_status():
            employee_status = EmployeeStatusPage(driver)
            employee_status.search_employee_status("ES001")
            employee_status.delete_employee_status("ES001")
#DATA LOADING 
        def consult_data():
            home.click_data_loading()
            data_loading = DataLoadingPage(driver)
            data_loading.consult_by_id('73')
        def search_data():
            data_loading = DataLoadingPage(driver)
            data_loading.search(id_value="73")
        def Add_data():   
            data_loading = DataLoadingPage(driver)
            data_loading.add_data_upload(description="Test Data Upload", type_value="Country", file_path=r"C:\Users\delph\OneDrive\\Desktop\\documentTEST.xlsx")     #save buttom don't work
            self.driver.refresh()
        def download_data():
            data_loading = DataLoadingPage(driver)
            data_loading.download_by_id('73')
            print('END OF GENERAL PARAMETER MENU')


        #EVALUATION PARAMETER 

#Evaluation_frequency
        def Add_Evaluation_frequency():
            home.click_evaluation_frequency()
            Eval_parameter = EvaluationFrequencyPage(driver)
            Eval_parameter.add(code="FREQ01",heading="Annual Evaluation",markupRate="1.5",type_value="da")  #input value has a problem
        def Search_Evaluation_frequency():
            Eval_parameter = EvaluationFrequencyPage(driver)
            Eval_parameter.search(code="2025")
        def Consult_Evaluation_frequency():
            Eval_parameter = EvaluationFrequencyPage(driver)
            Eval_parameter.consult("2025")
        def modify_evaluation_frequency():
            Eval_parameter = EvaluationFrequencyPage(driver)
            Eval_parameter.modify(
                target_id="2025",                 #NO SAVE BUTTON
                markeUp="2.0",
                heading="Annual Evaluation Updated")
#PROPERTIES
        def Add_properties():
            home.click_properties()
            properties = properties_Page(driver)
            properties.add(code="PROP01", designation="Propriété Alpha", size="10", dataType="tex")
        def Search_properties():
            properties = properties_Page(driver)
            properties.search(code="PROP0")
        def Consult_properties():
            properties = properties_Page(driver)
            properties.consult("PROP01")
        def Modify_properties():
            properties = properties_Page(driver)
            properties.modify(code="PROP01", designation="Propriété Alpha Modifiée", size="15", dataType="number")
        def Delete_properties():
            properties = properties_Page(driver)
            properties.delete("PROP01")
            self.driver.refresh()
#TYPE DE JUSTIFICATION
        def add_justification_type():
            home.click_evaluation_parameter()
            home.click_type_justification()
            justification = typeJustification_Page(driver)
            justification.add_type_justification(code='TJUS01', designation='proof belong to bill', 
            property_list = [{
                "property_code": "150",
                "mandatory": "no",
                "unique": "yes",
                "realization_value": "yes",
                "afficher": "no",
                "input_mode": "man"},
                {
                "property_code": "002",
                "mandatory": "yes",
                "unique": "no",
                "realization_value": "no",
                "afficher": "yes",
                "input_mode": "res"}])
        def modify_type_justification():
            justification = typeJustification_Page(driver)
            justification.modify_type_justification(code='TJUS01', new_code='', designation='edited proof belong to bill', 
            property_list = [{
                "property_code": "001",
                "mandatory": "yes",
                "unique": "no",
                "realization_value": "no",
                "afficher": "yes",
                "input_mode": "ma"}])
        def search_justification_type():
            justification = typeJustification_Page(driver)
            justification.search(code='TJUS01')
        def consult_justification_type():
            justification = typeJustification_Page(driver)
            justification.consult('sdas')
        def delete_justification_type():
            justification = typeJustification_Page(driver)
            justification.delete('TJUS01')
            self.driver.refresh()

#AUTOMATIC TYPE 
        def Add_automatic_type():
            home.click_evaluation_parameter()
            home.click_automatic_type()
            automatic_type = automaticType_Page(driver)     #Add function not working since there is no code in that section
            automatic_type.add(Type='databa', dataSource='aa')
        def search_automatic_type():
            automatic_type = automaticType_Page(driver)
            automatic_type.search(code="sada")
        def consult_automatic_type():
            automatic_type = automaticType_Page(driver)
            automatic_type.consult("sada")
        def modify_automatic_type():
            automatic_type = automaticType_Page(driver)
            automatic_type.modify(code='sada', dataSource='aaa')
            self.driver.refresh()
#Nature DE JUSTIFICATION
        def Add_nature_justification():
            home.click_evaluation_parameter()
            home.click_nature_justification()
            nature_justification = natureJustification_Page(driver)
            nature_justification.add_nature_justif(code="NAT002", designation="Justification Nature Example", justificatif_list=["002", "001"])
        def search_nature_justification():    
            nature_justification = natureJustification_Page(driver)
            nature_justification.search(code="NAT")
        def consult_nature_justification():   
            nature_justification = natureJustification_Page(driver)
            nature_justification.consult("NAT002")
        def modify_nature_justification():    
            nature_justification = natureJustification_Page(driver)
            nature_justification.modify(code="NAT002", support_doc=["001", "002"])
        def delete_nature_justification():    
            nature_justification = natureJustification_Page(driver)
            nature_justification.delete("NAT002")  #Supprime mais le text est incorrect
            self.driver.refresh()
#CRITERION
        def Add_criterion():
            home.click_evaluation_parameter()
            home.click_criterion()
            criterion = CriterionPage(driver)
            criterion.add_criterion(designation="Performance KPI", is_justification_required="Yes", is_constraint="No",calculation_func="co", synthesis_mode="cum", insertion_period="jan", weight="10",supporting_natures = ["nat"])
        def Search_criterion():
            criterion = CriterionPage(driver)
            criterion.search(code="CE")
        def modify_criterion():
            criterion = CriterionPage(driver)
            criterion.modify_criterion(code='CE2' ,designation="New Criterion", is_justification_required="No", constraint="Yes", calc_function="co", synthesis_mode="cum", insertion_period="no", supporting_docs=["001"])
        def consult_criterion():
            criterion = CriterionPage(driver)
            criterion.consult('CE1')
        def delete_criterion():
            criterion = CriterionPage(driver)
            criterion.delete('CE2') 
#CRITERIA BY FUNCTION
        def Add_criteria_Function():
            home.click_evaluation_parameter()
            home.click_criteria_function()
            criteriaFunc = CriteriaFunctionPage(driver)
            criteriaFunc.add_criteria_standards(function_name = "003", criterion_list = [("ed", "85")])
            self.driver.refresh()
        def search_criteria_Function():
            criteriaFunc = CriteriaFunctionPage(driver)
            criteriaFunc.search_by_function('003') 
        def modify_criteria_Function():
            criteriaFunc = CriteriaFunctionPage(driver)
            criteriaFunc.modify(code = "003 - DG", criterions = [("001", "2")])
        def consult_criteria_Function():
            criteriaFunc = CriteriaFunctionPage(driver)
            criteriaFunc.consult('003 - DG')
        def delete_criteria_Function():
            criteriaFunc = CriteriaFunctionPage(driver)
            criteriaFunc.delete('003 - DG')
#EVALUATION REPORT
        def download_Employee_config_Report():
            home.click_evaluation_parameter()
            home.click_evaluation_report()
            report = EvaluationReportPage(driver)    
            report.dowload_employeeCriteria()
        def  download_Statistic_Document_Standard_Objectives():
            report = EvaluationReportPage(driver)
            report.download_statistic_Doc()
        def download_Statistic_Achievement():
            report = EvaluationReportPage(driver)
            report.download_stat_Achivement("jan","dec")
            print('END OF EVALUATION PARAMETER MENU')
            home.click_evaluation_parameter()

        #JOB MANAGEMENT

#TRAINING
        def Add_training():
            home.click_job_training()
            train = trainingPage(driver)
            train.add('NETWORKING')          #Save Form persiste after success button
        def search_traing():
            train = trainingPage(driver)
            train.search('FORM')
        def consult_training():
            train = trainingPage(driver)
            train.consult('FORM00023')
        def modify_training():
            train = trainingPage(driver)
            train.modify('FORM00023', 'FORMATING')       #Form persist
            self.driver.refresh()
        def deLete_training():
            train = trainingPage(driver)
            train.delete('FORM00023')
#DIPLOMA
        def Add_diploma():
            home.click_job_management()
            home.click_job_diploma()
            diplome = diplomaPage(driver)
            diplomas = [
                        "Mechanical Engineering"
                    ]
            for diploma in diplomas:
                diplome.add(diploma)        #Creer mais le code est le meme partout
        def search_diploma():
            diplome = diplomaPage(driver)
            diplome.search('DIPL')
        def consult_diploma():
            diplome = diplomaPage(driver)
            diplome.consult('DIPL00001')
        def modify_diploma():
            diplome = diplomaPage(driver)
            diplome.modify('DIPL00001', 'cooking diploma')
        def delete_diploma():
            diplome = diplomaPage(driver)
            diplome.delete('DIPL00001')
#TACHE
        def Add_tache():
            home.click_job_tache()
            tache = tachePage(driver)
            taches = [
                        "Monthly Report Submission"
                    ]
            for item in taches:
                tache.add(item)
        def modify_tache():   
            tache = tachePage(driver)                    
            tache.modify('TACH00001', 'FISHING')      
        def search_tache():
            tache = tachePage(driver)
            tache.search(code='TACH00')
        def consult_tache():
            tache = tachePage(driver)
            tache.consult('TACH00001')
        def delete_tache():
            tache = tachePage(driver)
            tache.search(code='TACH00001')
            tache.delete('TACH00001')
            self.driver.refresh()
#COMPETENCE
        def Add_competance():
            home.click_job_management()
            home.click_job_competence()
            competence = competencePage(driver)
            competences=[
                        "CALCULATING"
                    ]
            for comp in competences:
                competence.add(comp)  
        def search_competance():
            competence = competencePage(driver)
            competence.search(code='COMP0000')
        def consult_competance():
            competence = competencePage(driver)
            competence.consult('COMP00001')
        def modify_competance():
            competence = competencePage(driver)
            competence.modify('COMP00001', 'UPDATED DRAWING')    
        def delete_competance():   
            competence = competencePage(driver)
            competence.delete('COMP00001')
#FILLIERE
        def Add_filliere():
            home.click_job_filliere()
            filliere = fillierePage(driver)
            fillieres = [
                "ENGINEERING"
            ]
            
            for fil in fillieres:
                filliere.add(fil)         #Form persiste  et creer plusieur avec le meme code
            self.driver.refresh()
        def Search_filliere():
            filliere = fillierePage(driver)
            filliere.search(code="FIL000")
        def consult_filliere():
            filliere = fillierePage(driver)
            filliere.consult("FIL00001")
        def modify_filliere():
            filliere = fillierePage(driver)
            filliere.modify("FIL00001", "UPDATED DESIGN") 
        def delete_filliere():
            filliere = fillierePage(driver)
            filliere.delete("FIL00001")
            print('END OF JOB MANAGEMENT MENU')
            self.driver.refresh()


        #PERSONAL

#EMPLOYEE
        def Export_Employee():
            home.click_Employee()
            Employees = EmployeesPage(driver)           
            Employees.search_employee(employee_id="0000")
            Employees.export()
        def Add_Simple_Employee():
            Employees = EmployeesPage(driver)  
            Employees.add(sex='ma', name='Achile Ryan', first_name='Tchouamo', dateBirth='01012005', mother_name='Maffotheu Mirabelle', place_birth='Yaounde V')        #Creer mais affiche la mauvaise fenetre
            self.driver.refresh()
        def print_employee():
            Employees = EmployeesPage(driver) 
            Employees.print()
        def search_employee():
            Employees = EmployeesPage(driver) 
            Employees.search_employee(employee_id=" ", first_name='tchouamo')
        def consult_employee():
            Employees = EmployeesPage(driver) 
            Employees.consult(firstname='Tchouamo')
        def Add_Employee_professional_Info():
            Employees = EmployeesPage(driver)
            Employees.search_employee(first_name='Tchouamo')
            Employees.add_professional_info(            #Working but error in the date function for employee end of contract
                Agency="001",
                hiredDate="01012022",
                endDate="01012025",
                confirmDate="01022022",
                status="na",
                position="Developer"
            )
        def add_employee_CV_info():
            Employees = EmployeesPage(driver)
            Employees.search_employee(first_name='Tchouamo')
            Employees.add_CV_info(
            #FORMATION
            title="Bachelor in Computer Science",       #Adding same formation input does not generate an error
            level="sa",
            Diploma="ghh",
            equivalence="sa",
            training="fo",
            filliere="d",
            school="PKFOKAM",
            mention="exc",
            startDate="01102015",
            endDate="01102018",
            #EXPERIENCE
            company="Tech Corp",
            phone="6799999",
            mail="corp@example.com",
            address="Tech Street 45",
            expStartDate="01012019",
            expEndDate="01012021",
            libelle="Software Developer",
            description="Worked on ERP systems",
            #APTITUDE
            aptName="Problem Solving",
            aptDetail="Excellent analytical skills",
            #LANGUE
            Lan_Language="eng",
            talk="pas",
            writing="pas",
            #OTHERS
            OtherCode="OC123",
            Other_Designation="Certified Scrum Master")
        def Add_employee_manager():
            Employees = EmployeesPage(driver)
            Employees.search_employee(first_name='Tchouamo')
            Employees.add_Manager_info(           #WORKING  en cas d'ajout du meme manager ne mes pas une erreur 
            firstname='Tchouamo',
            manager="00001"
            )
        def Add_Employee_Info_Basic():
            Employees = EmployeesPage(driver)
            Employees.search_employee(first_name='Tchouamo')
            Employees.add_basic_info(
            firstname='Tchouamo',
            # Basic Info
            title="dr",
            img_path="C:\\Users\\delph\\OneDrive\\Desktop\\img.jpeg",
            empSex='ma',
            country="cam",
            BirthCertNumber="BC123456",
            status="div",
            region="Centre",
            DoneOn="082025",
            FatherName="Paul John",
            
            # Family Situation
            famName="Jane John",
            famBirthDate="01012010",
            sex="ma",
            type="conj",
            certNumber="BC7890",
            
            # Identification
            piece="cni",
            Piecenumber="ID1234",
            Pieceplace="Yaoundé",
            delivreLe="01012015",
            expire="01012030",
            
            # Contacts
            emplCountry="Cameroon",
            emplcity="Yaoundé",
            emplAddress="123 Main St",
            emplPortable="678901234",
            emplMail="john@example.com",
            
            # Emergency Number
            emerContactName="Mary John",
            emerCountry="Cameroon",
            emerCity="Yaoundé",
            emerAddress="456 Side St",
            emerPortable="698765432",
            emerMail="mary@example.com",
            
            # Social Security
            SocialSec_Id="SS12345",
            SocialSec_Date="01012020",
            SocialSec_Place="Yaoundé",
            SocialSec_Employer="Company A",
            
            # Casier Judiciaire
            Jud_Esblishment="Yaoundé Court",
            MagistrateName="Judge Smith",
            CFI_established="01012021",
            JudDate="01012021"            
            )
        def Add_employee_BankAccount():
            Employees = EmployeesPage(driver)
            Employees.search_employee(first_name='Tchouamo')
            Employees.add_Employee_BankAccount_info(      #WORKING
            device="USD",
            AccountNum="1234567890",
            chapter="ewf",
            key="12",
            suffixe="001"
            )
        def Add_employee_Contract_Info():
            Employees = EmployeesPage(driver)
            Employees.search_employee(first_name='Tchouamo')
            Employees.add_contract_info(        #Working  mais disparais quand on chamge le contract
            firstname='Tchouamo',
            employee_type="sta"
            )
#ASSIGNMENT
        def Add_Assignment():
            home.click_personal()
            home.click_Assignment()
            assignment = Assignment_Page(driver)
            assignment.add(employee="00001", type='cel', element="002", ref_note="REF 123", datefin="01012025", effective_date="08132025")
        def search_Assgnment():
            assignment = Assignment_Page(driver)
            assignment.search(employee="00001")
        def consult_Asssignment():
            assignment = Assignment_Page(driver)
            assignment.consult()
        def Modify_Assignment():
            assignment = Assignment_Page(driver)
            assignment.modify(ref_note='Ref-0009', salaire='10000')      #Cannot modify
        def download_Assignment():
            assignment = Assignment_Page(driver)
            assignment.download()           #No action
            self.driver.refresh()
#CONTRACT
        def Add_Contract():
            home.click_personal()
            home.click_Contract()
            contract = Contract_Page(driver)
            contract.add(employee='00002', type='ess', startDate="01012025", DateFin="03122025")
        def search_Contract():
            contract = Contract_Page(driver)
            contract.search(employee="00002")
        def download_Contract():
            contract = Contract_Page(driver)
            contract.download()
        def consult_Contract():
            contract = Contract_Page(driver)
            contract.consult()
        def modify_conatract():
            contract = Contract_Page(driver)
            contract.modify(new_type="CDD", DateFin="08022025")  
        def delete_contract():     
            contract = Contract_Page(driver)
            contract.delete()
            print("END OF PERSONAL MENU")
            home.click_personal()
            self.driver.refresh()
            
        #RECRUITEMENT 

#ETAPES DU RECRUTEMENT
        def Add_ETAPE_RECRUTEMENT():
            home.click_Etape_Recrutement()
            EtapeRecruit = EtapeRecruitmentPage(driver)
            EtapeRecruit.add(code='REC02', designation='Step', ScoreMin='10', ScoreMax='20', type='p')  
        def consult_ETAPE_RECRUTEMENT():    
            EtapeRecruit = EtapeRecruitmentPage(driver)
            EtapeRecruit.consult(code='REC02')
        def Modify_ETAPE_RECRUTEMENT():    
            EtapeRecruit = EtapeRecruitmentPage(driver)
            EtapeRecruit.modify(code='REC02', new_designation='Step 2')
        def Search_ETAPE_RECRUTEMENT():  
            EtapeRecruit = EtapeRecruitmentPage(driver)  
            EtapeRecruit.search(code='REC')
        def delete_ETAPE_RECRUTEMENT():    
            EtapeRecruit = EtapeRecruitmentPage(driver)
            EtapeRecruit.delete(code='REC02')
            print("OTHER MENUS ARE NOT COMPLETED BY THE DEVELOPER OF EHR")
            home.click_recruitement()
            self.driver.refresh()
        #ADMINISTRATION

#PROFILE
        def Add_profile():
            home.click_administration()
            home.click_user_sub_profile()
            profile = AdministratonProfile_Page(driver)
            profile.add(code='EMP002', name='parker', type='emp', password='001', MaxSession='10000', MaxConnectionAttempt='100', UserNameValidity='100000',
                        PasswordValidity='2000', MinPassLength='6', MinDigNum='0', MinNumSpecialCharac='0', MinNumCapitalLetters='0')
        def duplicate_profile():
            profile = AdministratonProfile_Page(driver)
            profile.duplicate(code='upRH', new_code='ZAMBOU', name='STEVE')      #ne peut pas duplicate
        def modify_profile():
            profile = AdministratonProfile_Page(driver)
            profile.modify(code='P001', name='stagiare')
        def consult_profile():
            profile = AdministratonProfile_Page(driver)
            profile.consult(code='PR01')        #contains save and cancel button neeed to be change
        def delete_profile():
            profile = AdministratonProfile_Page(driver)
            profile.delete(code='PR01')         #can't delete
            self.driver.refresh()
        def Search_profile():
            profile = AdministratonProfile_Page(driver)
            profile.search(code='up')         #n'affiche pas les resultat du filtre mais detecte, affiche uniquement the action
            self.driver.refresh()
#LEVEL      
        def Add_Level():
            home.click_administration()
            home.click_user_management()
            home.click_user_sub_Level()
            level = AdministrationUserManagementLevel_Page(driver)
            level.add(code='L001', level='6', name='super', field1='ghjk', field2='ghj', field3='hcb', field4='enm')      #if you only fill field1, but not the rest of field, it will creat but pop up an operation failed
        def Search_Level():
            level = AdministrationUserManagementLevel_Page(driver)
            level.search('L001')
        def consult_Level():
            level = AdministrationUserManagementLevel_Page(driver)
            level.consult('L001')
        def modify_Level():
            level = AdministrationUserManagementLevel_Page(driver)
            level.modify(code='L001', name='parker')
        def delete_Level():
            level = AdministrationUserManagementLevel_Page(driver)
            level.delete('L001')
            self.driver.refresh()
#USER MENU
        def Add_User():
            home.click_administration()
            home.click_user_management()
            home.click_user_sub_users()
            user = AdministrationUser_User_Page(driver)
            user.add(UserName='Intelligentsia', name='parker', email='tchouamoryan654@gmail.com', type='user', profile='upro', languaage='eng', level='1')
        def search_User():
            user = AdministrationUser_User_Page(driver)
            user.search(UserName='intell')
        def Activate_User():
            user = AdministrationUser_User_Page(driver)     
            user.Action(action="validate")
        def Reset_Password():
            user = AdministrationUser_User_Page(driver)
            user.ResetPassword()
        def consult_user():
            user = AdministrationUser_User_Page(driver)
            user.consult_user('Intelligentsia')
        def Modify_User():
            user = AdministrationUser_User_Page(driver)
            user.modify_user(username='Intelligentsia', new_userName='parker')
        def Delete_User():
            user = AdministrationUser_User_Page(driver)
            user.search(UserName='parker')
            user.delete_user('parker')        #on peut pas suprimer
            print("END OF USER MANAGEMENT MENU")
            self.driver.refresh()
#LANGUAGE
        def Add_Language():
            home.click_administration()
            home.click_Language()
            Language = Languages_Page(driver)
            Language.add(code = "ES", name = "Spanish", mode = "left", flag = "flag-icon-gb", local = "es_ES", preferred = 'yes', active = 'no')        #form persist
        def consult_Language():
            Language = Languages_Page(driver)
            Language.consult('en')
        def Modify_Language():
            Language = Languages_Page(driver)
            Language.modify(code='en', name="Anglais")
        def delete_Language():
            Language = Languages_Page(driver)
            Language.delete('en')  
            self.driver.refresh()        
#COUNTRY
        def Add_Country():
            home.click_administration()
            home.click_Country()
            country = CountryPage(driver)
            country.add(ISO2_country_code='PT', name='Portugal', ISO3_country_code='PTG', numericCode='007', CallSign='351')
        def search_Country():
            country = CountryPage(driver)
            country.search(code='p')       #deesignation filter not working
        def modify_Country():
            country = CountryPage(driver)
            country.modify(Iso2_country_code='PT', name='CR7 country')
            self.driver.refresh()
        def consult_country():
            country = CountryPage(driver)
            country.consult('PT')
        def delete_Country():
            country = CountryPage(driver)
            country.delete('PT')
            print("END OF AMINISTRATION MENU")

        #ACCOUNTING

#CHAPTER
        def Add_Chapter():
            home.click_chapter()
            chapter_page = ChapterPage(driver)
            chapter_page.add_chapter("CH001", "Test Chapter")
        def search_chapter():
            chapter_page = ChapterPage(driver)
            chapter_page.search_chapter(code="CH00")
        def consult_chapter():
            chapter_page = ChapterPage(driver)
            chapter_page.consult_chapter("CH001")
        def modify_chapter():
            chapter_page = ChapterPage(driver)
            chapter_page.modify_chapter("CH001", "Modified Chapter")
        def delete_chapter():
            chapter_page = ChapterPage(driver)
            chapter_page.delete_chapter("CH001")
            self.driver.refresh()
#AGENCY ACCOUNT
        def consult_Agency_Account():
            home.click_Accounting()
            home.click_agency_accounts()
            agency_page = AgencyLogging_Page(driver)
            agency_page.consult("004")
        def modify_Agency_Account():
            agency_page = AgencyLogging_Page(driver)
            agency_page.modify("004", "ewf")
        def delete_Agency_Account():
            agency_page = AgencyLogging_Page(driver)        #ne supprime pas
            agency_page.delete("004")
        def search_Agency_Account():
            agency_page = AgencyLogging_Page(driver)
            agency_page.search(code="00")
            self.driver.refresh()
#LIASON ACCOUNT
        def consult_Liason_Account():
            home.click_Accounting()
            home.click_liaison_account()
            liaison_page = LiasonAccount_Page(driver)
            liaison_page.consult("003")
        def modify_Liason_Account():
            liaison_page = LiasonAccount_Page(driver)
            liaison_page.modify("003", "ewf")
        def delete_Liason_Acount():
            liaison_page = LiasonAccount_Page(driver)       #does not delete
            liaison_page.delete("004")
        def search_Liason_Account():
            liaison_page = LiasonAccount_Page(driver)
            liaison_page.search(code="001")
            self.driver.refresh()
#LOGGING TOPIC
        def Add_Logging_Topic():
            home.click_Accounting()
            home.click_logging_topics()
            logging_page = LoggingTopics_Page(driver)
            logging_page.add("LOG001", "Test Logging Topic", "22", "23", "c", "usd")
        def search_logging_Topic():
            logging_page = LoggingTopics_Page(driver)
            logging_page.search(code="LOG001")
        def modify_logging_Topic():
            logging_page = LoggingTopics_Page(driver)
            logging_page.modify(code="LOG001", designation="Test Logging Topic", denominateur="10", numerateur="43")
        def consult_logging_topic():
            logging_page = LoggingTopics_Page(driver)
            logging_page.consult("LOG001")
        def delete_logging_topic():
            logging_page = LoggingTopics_Page(driver)
            logging_page.delete("LOG001")
            self.driver.refresh() 
#EMPLOYEE ACCOUNT TYPE
        def Add_Employee_Account_Type():
            home.click_Accounting()
            home.click_employee_account_type()
            employee_account_page = EmployeeAccount_Page(driver)
            employee_account_page.add(code="EMP001", designation="EMP01", suffix='EMP', montantArrondi="1", SensArrondi='3')
        def search_Employee_Account_Type():
            employee_account_page = EmployeeAccount_Page(driver)
            employee_account_page.search(code="EMP00")
        def consult_Employee_Account_Type():
            employee_account_page = EmployeeAccount_Page(driver)
            employee_account_page.consult("EMP001")
        def modify_Employee_Account_Type():
            employee_account_page = EmployeeAccount_Page(driver)
            employee_account_page.modify(code="EMP001", montantArrondi="1" )
        def delete_Employee_Account_Type():
            employee_account_page = EmployeeAccount_Page(driver)
            employee_account_page.delete("EMP001")
            self.driver.refresh()
#ACCOUNTING ENTRIES
        def EXCEL_DOWNLOAD():
            home.click_Accounting()
            home.click_Accounting_entries()
            entries = AccountingEntriesPage(driver)
            entries.excelDowlaod('jan')
        def UNL_DOWNLOAD():
            entries = AccountingEntriesPage(driver)
            self.driver.refresh()
            entries.unlDowlaod('jan')
        def UNL_BY_AGENCY_DOWNLOAD():
            entries = AccountingEntriesPage(driver)
            self.driver.refresh()
            entries.UnlByAgencyDowlaod('jan')
            print("END OF ACCOUNTING MENU")
        #LOAN MANAGEMENT

#TYPE OF LOAN
        def Add_Loan_Type():
            home.click_Type_of_loan()
            loan_type = LoanTypePage(driver)
            loan_type.add_loan_type("TEST123", "Test Loan Type 1")
        def search_loan_type():
            loan_type = LoanTypePage(driver)
            loan_type.search_loan_type(code="TEST")
        def consult_loan_type():
            loan_type = LoanTypePage(driver)
            loan_type.consult_loan_type("TEST123")
        def modify_loan_type():
            loan_type = LoanTypePage(driver)
            loan_type.modify_loan_type("TEST123", "Modified Test Loan Type")
        def delete_loan_type():
            loan_type = LoanTypePage(driver)
            loan_type.delete_loan_type("TEST123")
            print("END OF LOAN MANAGEMENT MENU OTHER SUB-MENU ARE NOT USUABLE")
            self.driver.refresh()

        #OCCUPATIONAL MEDICINE

#DOCTORS
        def Add_Doctor():
            home.click_doctors()
            doctor = DoctorPage(driver)
            doctor.add(
                titre="Dr.",
                hospital="Central",
                name="Doe",
                firstname="John",
                specialization="sur",
                country="Cameroon",
                city="Yaounde",
                address="Street 123",
                portable="699999999",
                email="johndoe@example.com"
            )
        def consult_Doctor():
            doctor = DoctorPage(driver)
            doctor.consult(phone="699999999")
        def modify_Doctor():
            doctor = DoctorPage(driver)
            doctor.modify(
                phone="699999999",
                new_name="Tomas",
                firstname="Andrey",)
        def delete_Doctor():
            doctor = DoctorPage(driver)
            doctor.delete(phone="699999999")
        def search_Doctor():
            doctor = DoctorPage(driver)     #search by name is not working
            doctor.search(hospital='cen')
            self.driver.refresh()
#HOSPITAL
        def Add_Hospital():
            home.click_occupational_medicine()
            home.click_Hospitals()
            hospitals = HostpitalPage(driver)
            hospitals.add(
            label="GENERAL Hospital",
            location="Douala",
            country="Cameroon",
            region="Littoral",
            city="Douala",
            Contact_country="Cameroon",
            Contact_city="Douala",
            Contact_address="Bonapriso, Avenue 12",
            Contact_portable="699123456",
            Contact_email="central.hospital@test.com")
        def search__hospital():
            hospitals = HostpitalPage(driver)
            hospitals.search(label='gene')
        def modify_hospital():
            hospitals = HostpitalPage(driver)
            hospitals.modify(
                libelle="GENERAL Hospital",   
                label="GENERAL",
                location="Douala II",
                country="Cameroon",
                region="Littoral",
                city="Douala",
                Contact_country="Cameroon",
                Contact_city="Douala",
                Contact_address="Bonapriso, Avenue 15",
                Contact_portable="677987654",
                Contact_emai="updated.hospital@test.com")     #If duplicate no pop up message
        def consult_hospital():
            hospitals = HostpitalPage(driver)
            hospitals.consult("GENERAL")    
        def delete_hospital():
            hospitals = HostpitalPage(driver)
            hospitals.search(label='gene')
            hospitals.delete("GENERAL")
            self.driver.refresh()
#ANALYSIS LABORATORIES
        def Add_Laboratory():
            home.click_occupational_medicine()
            home.click_Analysis_laboratories()
            analysis=AnalysisLaboratoriesPage(driver)    
            analysis.add(
                label="BioTest",
                location="Ekounou",
                country="Cameroon",
                region="Centre",
                city="Yaoundé",
                Contact_country="Cameroon",
                Contact_city="Yaoundé",
                Contact_address="Carrefour Jouvence",
                Contact_portable="670000001",
                Contact_mail="biotest@example.com")
        def search_Laboratories():
            analysis=AnalysisLaboratoriesPage(driver)
            analysis.search(label="bio")
        def modify_Laboratories():
            analysis=AnalysisLaboratoriesPage(driver)
            analysis.modify(
                libelle="BioTest",
                location="Melen",
                country="Cameroon",
                region="Centre",
                city="Yaoundé",
                Contact_country="Cameroon",
                Contact_city="Yaoundé",
                Contact_address="New Road",
                portable="670000002",
                email="biotest_updated@example.com")
        def consult_Laboratories():
            analysis=AnalysisLaboratoriesPage(driver)
            analysis.consult("BioTest")
        def delete_Analysis():
            analysis=AnalysisLaboratoriesPage(driver)
            analysis.delete("BioTest")
            self.driver.refresh()
#TYPE DE VISITE
        def Add_Type_visite():
            home.click_occupational_medicine()
            home.click_Type_visit()
            visit= TypeVisistePage(driver)
            visit.add(libelle='Afternoon visite', alertDate='09232025', daysBefore='2', autoConvoc='yes', examination='DEN')
        def search_Type_Visite():
            visit= TypeVisistePage(driver)          #SEARCH BOX HAS A PROBLEM
            visit.search('VIST000')
        def consult_Type_Visite():
            visit= TypeVisistePage(driver)
            visit.consult('VIST0005')
        def modify_Type_Visite():
            visit= TypeVisistePage(driver)
            visit.modify(code='VIST0005',libelle='LATE NIGHT VISITE')
        def delete_Type_Visite():
            visit= TypeVisistePage(driver)
            visit.delete('VIST0005')
            self.driver.refresh()
#MEDICAL EXAMINATION
        def Add_Medical_Examination():
            home.click_occupational_medicine()
            home.click_medical_examinations()
            examen = MedicalExaminationPage(driver)
            examen.add(libelle="BOUCHE", prix='25000', description='examen bucale', medecin=["park"], laboratories=["int"] )      #ne suit pas la chronologie
        def search_Medical_Examination():
            examen = MedicalExaminationPage(driver)
            examen.search(code='EXA0008')
        def consult_Medical_Examination():
            examen = MedicalExaminationPage(driver)
            examen.consult('EXA0008')
        def modify_Medical_Examination():
            examen = MedicalExaminationPage(driver)
            examen.modify(code='EXA0008', libelle="YEUX", prix='15000', description='EXAMEN DES YEUX')
        def delete_Medical_Examination():
            examen = MedicalExaminationPage(driver)
            examen.delete('EXA0008')      #supprime mais affiche le mauvais pop up
            self.driver.refresh()
#SPECIALIZATION
        def Add_Specialization():
            home.click_occupational_medicine()
            home.click_specialization()
            spec = SpecializationPage(driver)
            spec.add('surgery')       
        def search_specialization():
             spec = SpecializationPage(driver)
             spec.search('SPE0011')
        def modify_specialization():
            spec = SpecializationPage(driver)
            spec.modify('SPE0011', 'dentist')   
        def consult_specialization():
            spec = SpecializationPage(driver)
            spec.consult('SPE0011')
        def delete_specialization():
            spec = SpecializationPage(driver)
            spec.delete('SPE0011')
            self.driver.refresh()
#MEDICAL SUMMONSES
        def Add_medical_summonses():
            home.click_occupational_medicine()
            home.click_medical_summones()
            summonses = MedicalSummonsesPage(driver)
            summonses.add(type_visite='as', employee='0001', comment='Only at a particular time')
        def consult_medical_summonses():
            summonses = MedicalSummonsesPage(driver)
            summonses.consult('CONVOC0001')
        def search_medical_summonses():
            summonses = MedicalSummonsesPage(driver)
            summonses.search(employee='12')
            print('END OF OCCUPATIONAL MEDICINE MENU')
            self.driver.refresh()
            
        #ABSENCE MANAGEMENT

#CONFIGURATION CONGE
        def Add_Config_Conges():
            home.click_configuration_conge()
            config_conge = ConfigureCongePage(driver)
            config_conge.add(code='ABS0001', designation='ABS0001', numDayGranted='2', DelayApp='5', color='#00ff00', paidLeave='yes', MaxAllocation='200000')
        def search_Config_Conges():
            config_conge = ConfigureCongePage(driver)       #INSIDE TABLE NO CODE SO WE CAN'T SEARCH EASILY
            config_conge.search('ABS') 
        def consult_Config_Conges():
            config_conge = ConfigureCongePage(driver)
            config_conge.consult('ABS0001')
        def modify_Config_Conges():
            config_conge = ConfigureCongePage(driver)
            config_conge.modify(code='ABS0001', designation='ABS0004')
        def delete_Config_Conges():
            config_conge = ConfigureCongePage(driver)
            config_conge.delete('ABS0001')
            self.driver.refresh()
#PLANNING CONGES ANNUEL
        def See_Planning_DE_CONGE_ANNUEL():
            home.click_absence_management()
            home.click_planning_conges_annuels()
            Planning_DE_conges = Planning_DE_congesPage(driver)
            Planning_DE_conges.see_Planning_DE_Conges_ANNUEL()
#PlANING DE CONGES VALIDES
        def See_Planning_DE_CONGE_VALIDER():
            home.click_planning_conges_valides()
            planningValider = Planning_DE_congesPage(driver)
            planningValider.see_Planning_DE_Conges_ANNUEL()
            print('END OF ABSENCE MANAGEMENT MENU')
            self.driver.refresh()

        #SANCTION MANAGEMENT

#TYPE SANCTION
        def Add_Sanction_Type():
            home.click_type_sanction()
            typeSanction = SanctionTypesPage(driver)
            typeSanction.add(code="S001", designation="Retard", layout="Yes", duration="3")
        def search_Sanction_Type():
            typeSanction = SanctionTypesPage(driver)
            typeSanction.search(code="S00")
        def consult_Sanction_Type():
            typeSanction = SanctionTypesPage(driver)
            typeSanction.consult('S001')
        def modify_Sanction_Type():
            typeSanction = SanctionTypesPage(driver)
            typeSanction.modify(code="S001", designation="Retard Modifié")
        def delete_Sanction_Type():
            typeSanction = SanctionTypesPage(driver)
            typeSanction.delete('S001')
            self.driver.refresh()
#DISCIPLINARY Note TYPE
        def Add_DisciplinaryNote():
            home.click_sanction_management()
            home.click_disciplinary_note_type()
            discipline = DisciplinaryNoteTypesPage(driver)
            discipline.add("N001", "Absence injustifier", '2')
        def search_DisciplinaryNote():
            discipline = DisciplinaryNoteTypesPage(driver)
            discipline.search(code="N00")
        def consult_DisciplinaryNote():
            discipline = DisciplinaryNoteTypesPage(driver)
            discipline.consult("N001")
        def modify_DisciplinaryNote():
            discipline = DisciplinaryNoteTypesPage(driver)
            discipline.modify(code="N001", designation="Erreur")
        def delete_DisciplinaryNote():
            discipline = DisciplinaryNoteTypesPage(driver)
            discipline.delete("N001")
            self.driver.refresh()
#FAULT
        def Add_Fault():
            home.click_sanction_management()
            home.click_fault()
            faults_page = FaultsPage(driver)
            faults_page.add("F001", "Faute grave")
        def search_Fault():
            faults_page = FaultsPage(driver)
            faults_page.search(code="F00")
        def consult_Fault():
            faults_page = FaultsPage(driver)
            faults_page.consult("F001")
        def modify_Fault():
            faults_page = FaultsPage(driver)
            faults_page.modify("F001", designation="Faute modifiée")
        def delete_Fault():
            faults_page = FaultsPage(driver)
            faults_page.delete("F001")
            self.driver.refresh()
#SANCTION LIST
        def search_Sanction_list():
            home.click_sanction_management()
            home.click_sanction_list()
            sanction = SanctionPage(driver)
            sanction.search(employee_name="adam", status="")
        def consult_Sanction_list():
            sanction = SanctionPage(driver)
            sanction.consult()
        def delete_Sanction_list():
            sanction = SanctionPage(driver)
            sanction.delete()
            print("END OF SANCTION MANAGEMENT MENU")
            self.driver.refresh()

        #MISSION MANAGEMENT
        
#MISSION EXPENSES
        def Add_Mission_Expenses():
            home.click_mission_expenses()
            mission = MissionExpensePage(driver)
            mission.add_expense(code="EXP001", designation="Travel Expenses", amount="20")
        def search_Mission_Expenes():
            mission = MissionExpensePage(driver)
            mission.search_expense("EXP00")
        def modify_Mission_Expenes():
            mission = MissionExpensePage(driver)
            mission.modify_expense(code="EXP001", new_designation="Updated Travel Expenses")
        def consult_Mission_Expenes():
            mission = MissionExpensePage(driver)
            mission.consult_expense("EXP001")
        def delete_Mission_Expenes():
            mission = MissionExpensePage(driver)
            mission.delete_expense("EXP001")
            self.driver.refresh()
#MISSION SECTION
        def Add_Mission_Section():
            home.click_mission_management()
            home.click_mission_sections()
            section = MissionSectionPage(driver)
            section.add("SEC001", "Section 1", "#E81AB8")   #CREATES DUPLICATE BUT NO ERREUR
        def search_Mission_Section():
            section = MissionSectionPage(driver)
            section.search("SEC00")
        def consult_Mission_Section():
            section = MissionSectionPage(driver)
            section.consult("SEC001")
        def modify_Mission_Section():
            section = MissionSectionPage(driver)
            section.modify("SEC001", "Updated Section 2", "#CEE712")
        def delete_Mission_Section():
            section = MissionSectionPage(driver)
            section.delete("SEC001")
            self.driver.refresh()
#MISSION CONFIGURATION
        def Add_Mission_CONFIGURATION():
            home.click_mission_management()
            home.click_mission_config()
            config = MissionConfigPage(driver)
            config.add_mission(code="M001",designation="M001",delayDate="5",color="#31D54A", prorata='no', amount='10000')
        def search_Mission_CONFIGURATION():
            config = MissionConfigPage(driver)      #MISSION CODE NOT VISIBLE IN THE TABLE OF RESULT
            config.search_mission("M00")
        def consult_Mission_CONFIGURATION():
            config = MissionConfigPage(driver)
            config.consult_mission("M001")
        def modify_Mission_CONFIGURATION():
            config = MissionConfigPage(driver)
            config.modify_mission(code="M001", new_designation="Updated Mission 3")     #WHEN CHANGNG THE CODE THE ACTION BUTTOMS FOR MODIFY AND DELETE ARE NOT MORE THERE
        def delete_Mission_CONFIGURATION():
            config = MissionConfigPage(driver)
            config.delete_mission("Updated Mission 3")
            self.driver.refresh()
#PLANNING VALIDATED MISSION
        def See_Planning_Validated_Mission():
            home.click_mission_management()
            home.click_planning_validated_mission()
            planning = PlanningValidatedPage(driver)
            planning.automate_planning_view()
            print("END OF MISSION MANAGEMENT MENU")
            self.driver.refresh()

        #TRAINING MANAGEMENT

#TRAINING LEVEL
        def Add_Training_Level():
            home.click_training_level()
            train_level = TrainingLevelPage(driver)
            train_level.add("Niveau Test")
        def search_Training_Level():
            train_level = TrainingLevelPage(driver)
            train_level.search(code="0002")
        def modify_Training_Level():
            train_level = TrainingLevelPage(driver)
            train_level.modify("0002", "Niveau Test Modifié")
        def consult_Training_Level():
            train_level = TrainingLevelPage(driver)
            train_level.consult("0002")
        def delete_Training_Level():
            train_level = TrainingLevelPage(driver)
            train_level.delete("0002")
            self.driver.refresh()
#TRAINING COMPANY
        def Add_Training_Company():
            home.click_training_management()
            home.click_training_company()
            training_company = TrainingCompanyPage(driver)
            training_company.add(designation="Company A", company_type="sar")
        def Search_Training_Company():
            training_company = TrainingCompanyPage(driver)
            training_company.search(code="0002")
        def Consult_Training_Company():
            training_company = TrainingCompanyPage(driver)
            training_company.consult(code="0002")
        def Modify_Training_Company():
            training_company = TrainingCompanyPage(driver)
            training_company.modify(code="0002", new_designation="Company A Updated", company_type="ET")
        def Delete_Training_Company():
            training_company = TrainingCompanyPage(driver)
            training_company.delete(code="0002")
            self.driver.refresh()
#TYPE OF FROMATION
        def Add_Type_Formation():
            home.click_training_management()
            home.click_type_formation()
            type_formation = TypeFormationPage(driver)
            type_formation.add("EXTRA")
        def search_Type_Formation():
            type_formation = TypeFormationPage(driver)
            type_formation.search("0002")
        def modify_Type_Formation():   
            type_formation = TypeFormationPage(driver)
            type_formation.modify("0002", "TYPE MODIFIE")
        def consult_Type_Formation():
            type_formation = TypeFormationPage(driver)
            type_formation.consult("0002")
        def delete_Type_Formation():
            type_formation = TypeFormationPage(driver)
            type_formation.delete("0002")
            self.driver.refresh()
#CATEGORY FORMATION
        def Add_Categories_Formation():
            home.click_training_management()
            home.click_categorie_formation()
            categoryFormation = CategoryFormationPage(driver)
            categoryFormation.add("FORMATION 1")
        def search_Categories_Formation():
            categoryFormation = CategoryFormationPage(driver)
            categoryFormation.search("21221")
        def modify_Categories_Formation():
            categoryFormation = CategoryFormationPage(driver)
            categoryFormation.modify(code='21221', new_designation='Modified Formation')
        def consult_Categories_Formation():
            categoryFormation = CategoryFormationPage(driver)
            categoryFormation.consult('21221')
        def delete_Categories_Formation():
            categoryFormation = CategoryFormationPage(driver)
            categoryFormation.delete('21221')
            self.driver.refresh()
#ELEMENT FACTURATION
        def Add_Elemenet_Facturation():
            home.click_training_management()
            home.click_element_facturation()
            elementFac = ElementFacturationnPage(driver)
            elementFac.add(code='ELEFAC0001', intitule='FACTURE no1', AccNumber='2156300285', key='1412', suffix='EF1', chapter='ewf')
        def modify_Elemenet_Facturation():
            elementFac = ElementFacturationnPage(driver)
            elementFac.modify(code='ELEFAC0001', intitule='Modified Facture', AccNumber='001112382368', key='135')
        def search_Elemenet_Facturation():
            elementFac = ElementFacturationnPage(driver)
            elementFac.search(code='ELEFAC')
        def consult_Elemenet_Facturation():
            elementFac = ElementFacturationnPage(driver)
            elementFac.consult('ELEFAC0001')
        def delete_Elemenet_Facturation():
            elementFac = ElementFacturationnPage(driver)
            elementFac.delete('ELEFAC0001')
            self.driver.refresh()
#EVALUATION CRITERIA
        def Add_Evaluation_Criteria():
            home.click_training_management()
            home.click_evaluation_criteria()
            evalCrit = EvaluationCriteriaPage(driver)
            evalCrit.add(designation="Punctuality")
        def consult_Evaluation_Criteria():
            evalCrit = EvaluationCriteriaPage(driver)
            evalCrit.consult(code="21801")
        def search_Evaluation_Criteria():
            evalCrit = EvaluationCriteriaPage(driver)
            evalCrit.search(code="21801")
        def modify_Evaluation_Criteria():
            evalCrit = EvaluationCriteriaPage(driver)
            evalCrit.modify(code="21801", new_designation="Punctuality Updated")
        def delete_Evaluation_Criteria():
            evalCrit = EvaluationCriteriaPage(driver)
            evalCrit.delete(code="21801")
            self.driver.refresh()
#TRAINING OFFER 
        def Add_Training_Offer():
            home.click_training_management()
            trainingOffer = trainingPage(driver)
            trainingOffer.add(
                designation="Python Automation Training",
                enterpriseFormation="0001",
                typeFormation="0001",
                categoryFormation="0001",
                trainingLevel="0001",
                Cost="250000",
                duration="50",
                file_path="C:\\Users\\Ryan Parker\\Desktop\\img.jpeg",
                trainingObjective="Learn Python automation with Selenium",
                TrainingDescription="Covers Selenium, PyTest, and Page Object Model."       #SAVE BUTTON NO ACTION AFTER CLICKING
            )
            print('OTHER SECTION COULD NOT BE COMPLETED BECAUSE OF WEB SITE FAILURE')
            self.driver.refresh()
#TRAINING SESSION

#BESOIN TRAINING

#PLANNING FORMATION
        def see_Planning_Formation():
            home.click_planning_formation()
            planning = PlaningFormationPage(driver)
            planning.see_PlanningFormation()
            print('END OF TRAINING MANAGEMENT MENU')
            home.click_training_management()

        self.run_section("Login", test_login)
        self.run_section("Adding_Exercise", Adding_Exercise)
        self.run_section("Delete_Exercise", Delete_Exercise)
        self.run_section("Modify_Exercise", Modify_Exercise)
        self.run_section("Start_Exercise", Start_Exercise)
        self.run_section("Close_Exercise", Close_Exercise)
        self.run_section("Search_Exercise", Search_Exercise)
        self.run_section("Adding_Currency", Adding_Currency)
        self.run_section("Consult_Currency", Consult_Currency)
        self.run_section("Modify_Currency", Modify_Currency)
        self.run_section("Set_Default_Currency", Set_Default_Currency)
        self.run_section(" Delete_Currency",  Delete_Currency)
        self.run_section("Search_Currency", Search_Currency)
        self.run_section("Add_Function", Add_Function)
        self.run_section("Search_Function", Search_Function)
        self.run_section("Consult_Function", Consult_Function) 
        self.run_section("Modify_Funcion", Modify_Funcion)                             
        self.run_section("Delete_Function", Delete_Function)
        self.run_section("Add_Grade", Add_Grade)
        self.run_section("search_grade", search_grade)
        self.run_section("Consult_grade", Consult_grade)
        self.run_section("Modify_grade", Modify_grade)
        self.run_section("delete_grade", delete_grade)
        self.run_section("Add_class", Add_class)
        self.run_section("Search_Class", Search_Class)
        self.run_section("consult_class", consult_class)
        self.run_section("modify_class", modify_class)
        self.run_section("delete_class", delete_class)
        self.run_section("Add_part_type_id", Add_part_type_id)
        self.run_section("search_part_type_id", search_part_type_id)
        self.run_section("consult_parttype_id", consult_parttype_id)
        self.run_section("modify_part_type_id",  modify_part_type_id)
        self.run_section("delete_part_type_id", delete_part_type_id)
        self.run_section("Add_employee_status", Add_employee_status)
        self.run_section("search_employee_status", search_employee_status)
        self.run_section("consult_employee_status", consult_employee_status)
        self.run_section("modify_employee_status", modify_employee_status)
        self.run_section("delete_employee_status", delete_employee_status)
        self.run_section("consult_data", consult_data)
        self.run_section("search_data", search_data)
        self.run_section("Add_data", Add_data)
        self.run_section("download_data", download_data)
        self.run_section("Add_Evaluation_frequency", Add_Evaluation_frequency)
        self.run_section("Search_Evaluation_frequency", Search_Evaluation_frequency)
        self.run_section("Consult_Evaluation_frequency", Consult_Evaluation_frequency)
        self.run_section("modify_evaluation_frequency",  modify_evaluation_frequency)
        self.run_section("Add_properties", Add_properties)
        self.run_section("Search_properties", Search_properties)
        self.run_section("Consult_properties", Consult_properties)
        self.run_section("Modify_properties", Modify_properties)
        self.run_section("Delete_properties", Delete_properties)
        self.run_section("add_justification_type", add_justification_type)
        self.run_section("modify_type_justification", modify_type_justification)
        self.run_section("search_justification_type", search_justification_type)
        self.run_section("consult_justification_type", consult_justification_type)
        self.run_section("delete_justification_type", delete_justification_type)
        self.run_section("Add_automatic_type", Add_automatic_type)
        self.run_section("consult_automatic_type", consult_automatic_type)
        self.run_section("modify_automatic_type", modify_automatic_type)
        self.run_section("search_automatic_type", search_automatic_type)
        self.run_section("Add_nature_justification", Add_nature_justification)
        self.run_section("search_nature_justification", search_nature_justification)
        self.run_section("consult_nature_justification", consult_nature_justification)
        self.run_section("modify_nature_justification", modify_nature_justification)
        self.run_section("delete_nature_justification", delete_nature_justification)
        self.run_section("Add_criterion", Add_criterion)
        self.run_section("Search_criterion", Search_criterion)
        self.run_section("modify_criterion", modify_criterion)
        self.run_section("consult_criterion", consult_criterion)
        self.run_section("delete_criterion", delete_criterion)
        self.run_section("Add_criteria_Function", Add_criteria_Function)
        self.run_section("search_criteria_Function", search_criteria_Function)
        self.run_section("modify_criteria_Function", modify_criteria_Function)
        self.run_section("consult_criteria_Function", consult_criteria_Function)
        self.run_section("delete_criteria_Function", delete_criteria_Function)
        self.run_section("download_Employee_config_Report", download_Employee_config_Report)
        self.run_section("download_Statistic_Document_Standard_Objectives", download_Statistic_Document_Standard_Objectives)
        self.run_section("download_Statistic_Achievement", download_Statistic_Achievement)
        self.run_section("Add_training", Add_training)
        self.run_section("search_traing", search_traing)
        self.run_section("consult_training", consult_training)
        self.run_section("modify_training", modify_training)
        self.run_section("deLete_training", deLete_training)
        self.run_section(" Add_diploma",  Add_diploma)
        self.run_section("search_diploma", search_diploma)
        self.run_section("consult_diploma", consult_diploma)
        self.run_section("modify_diploma", modify_diploma)
        self.run_section("delete_diploma", delete_diploma)
        self.run_section("Add_tache", Add_tache)
        self.run_section("modify_tache", modify_tache)
        self.run_section("search_tache", search_tache)
        self.run_section("consult_tache", consult_tache)
        self.run_section("delete_tache", delete_tache)
        self.run_section("Add_competance", Add_competance)
        self.run_section("search_competance", search_competance)
        self.run_section("consult_competance", consult_competance)
        self.run_section("modify_competance", modify_competance)
        self.run_section("delete_competance", delete_competance)
        self.run_section("Add_filliere", Add_filliere)
        self.run_section("Search_filliere", Search_filliere)
        self.run_section("consult_filliere", consult_filliere)
        self.run_section("modify_filliere", modify_filliere)
        self.run_section("delete_filliere", delete_filliere)
        self.run_section("Export_Employee", Export_Employee)
        self.run_section("Add_Simple_Employee", Add_Simple_Employee)
        self.run_section("print_employee", print_employee)
        self.run_section("search_employee", search_employee)
        self.run_section("consult_employee", consult_employee)
        # # self.run_section("Add_Employee_professional_Info", Add_Employee_professional_Info)
        # # self.run_section("add_employee_CV_info", add_employee_CV_info)
        self.run_section("Add_employee_manager", Add_employee_manager)
        # # self.run_section("Add_Employee_Info_Basic", Add_Employee_Info_Basic)
        # # self.run_section("Add_employee_BankAccount", Add_employee_BankAccount)
        self.run_section("Add_employee_Contract_Info", Add_employee_Contract_Info)
        self.run_section("Add_Assignment", Add_Assignment)
        self.run_section("search_Assgnment", search_Assgnment)
        self.run_section("consult_Asssignment", consult_Asssignment)
        self.run_section("Modify_Assignment", Modify_Assignment)
        self.run_section("download_Assignment", download_Assignment)
        self.run_section("Add_Contract", Add_Contract)
        self.run_section("search_Contract", search_Contract)
        self.run_section("consult_Contract", consult_Contract)
        self.run_section("download_Contract", download_Contract)
        self.run_section("modify_conatract", modify_conatract)
        self.run_section("delete_contract", delete_contract)
        self.run_section("Add_ETAPE_RECRUTEMENT", Add_ETAPE_RECRUTEMENT)
        self.run_section("consult_ETAPE_RECRUTEMENT", consult_ETAPE_RECRUTEMENT)
        self.run_section("modify_ETAPE_RECRUTEMENT", Modify_ETAPE_RECRUTEMENT)
        self.run_section("search_ETAPE_RECRUTEMENT", Search_ETAPE_RECRUTEMENT)
        self.run_section("delete_ETAPE_RECRUTEMENT", delete_ETAPE_RECRUTEMENT)
        self.run_section("Add_profile", Add_profile)
        self.run_section("duplicate_profile", duplicate_profile)
        self.run_section(" modify_profile",  modify_profile)
        self.run_section("consult_profile", consult_profile)
        self.run_section("delete_profile", delete_profile)
        self.run_section("Search_profile", Search_profile)
        self.run_section("Add_Level", Add_Level)
        self.run_section("Search_Level", Search_Level)
        self.run_section("consult_Level", consult_Level)
        self.run_section("modify_Level", modify_Level)
        self.run_section("delete_Level", delete_Level)
        self.run_section("Add_User", Add_User)
        self.run_section("search_User", search_User)
        self.run_section("Activate_User", Activate_User)
        self.run_section("Reset_Password", Reset_Password)
        self.run_section("consult_user", consult_user)
        self.run_section("Modify_User", Modify_User)
        self.run_section("Delete_User", Delete_User)
        self.run_section("Add_Language", Add_Language)
        self.run_section("consult_Language", consult_Language)
        self.run_section("Modify_Language", Modify_Language)
        self.run_section("delete_Language", delete_Language)
        self.run_section("Add_Country", Add_Country)
        self.run_section("search_Country", search_Country)
        self.run_section("modify_Country", modify_Country)
        self.run_section("consult_country", consult_country)
        self.run_section("delete_Country",delete_Country)
        self.run_section("Add_Chapter", Add_Chapter)
        self.run_section("search_chapter", search_chapter)
        self.run_section("consult_chapter", consult_chapter)
        self.run_section("modify_chapter", modify_chapter)
        self.run_section("delete_chapter", delete_chapter)
        self.run_section("consult_Agency_Account", consult_Agency_Account)
        self.run_section("modify_Agency_Account", modify_Agency_Account)
        self.run_section("delete_Agency_Account", delete_Agency_Account)
        self.run_section("search_Agency_Account", search_Agency_Account)
        self.run_section("consult_Liason_Account", consult_Liason_Account)
        self.run_section("modify_Liason_Account", modify_Liason_Account)
        self.run_section("delete_Liason_Acount", delete_Liason_Acount)
        self.run_section("search_Liason_Account", search_Liason_Account)
        self.run_section("Add_Logging_Topic", Add_Logging_Topic)
        self.run_section("search_logging_Topic", search_logging_Topic)
        self.run_section("modify_logging_Topic", modify_logging_Topic)
        self.run_section(" consult_logging_topic",  consult_logging_topic)
        self.run_section("delete_logging_topic", delete_logging_topic)
        self.run_section("Add_Employee_Account_Type", Add_Employee_Account_Type)
        self.run_section("search_Employee_Account_Type", search_Employee_Account_Type)
        self.run_section("consult_Employee_Account_Type", consult_Employee_Account_Type)
        self.run_section("modify_Employee_Account_Type", modify_Employee_Account_Type)
        self.run_section("delete_Employee_Account_Type", delete_Employee_Account_Type)
        self.run_section("EXCEL_DOWNLOAD", EXCEL_DOWNLOAD)
        self.run_section("UNL_DOWNLOAD", UNL_DOWNLOAD)
        self.run_section("UNL_BY_AGENCY_DOWNLOAD", UNL_BY_AGENCY_DOWNLOAD)
        self.run_section("Add_Loan_Type", Add_Loan_Type)
        self.run_section("search_loan_type", search_loan_type)
        self.run_section("consult_loan_type", consult_loan_type)
        self.run_section("modify_loan_type", modify_loan_type)
        self.run_section("delete_loan_type", delete_loan_type)
        self.run_section("Add_Doctor", Add_Doctor)
        self.run_section("consult_Doctor", consult_Doctor)
        self.run_section("modify_Doctor", modify_Doctor)
        self.run_section("delete_Doctor", delete_Doctor)
        self.run_section("search_Doctor", search_Doctor)
        self.run_section("Add_Hospital", Add_Hospital)
        self.run_section("search__hospital", search__hospital)
        self.run_section("modify_hospital", modify_hospital)
        self.run_section("consult_hospital", consult_hospital)
        self.run_section("delete_hospital", delete_hospital)
        self.run_section("Add_Laboratory", Add_Laboratory)
        self.run_section("search_Laboratories", search_Laboratories)
        self.run_section("modify_Laboratories", modify_Laboratories)
        self.run_section("consult_Laboratories", consult_Laboratories)
        self.run_section("delete_Analysis",  delete_Analysis)
        self.run_section("Add_Type_visite", Add_Type_visite)
        self.run_section("search_Type_Visite", search_Type_Visite)
        self.run_section("consult_Type_Visite", consult_Type_Visite)
        self.run_section("modify_Type_Visite", modify_Type_Visite)
        self.run_section("delete_Type_Visite", delete_Type_Visite)
        self.run_section("Add_Medical_Examination", Add_Medical_Examination)
        self.run_section("search_Medical_Examination", search_Medical_Examination)
        self.run_section("consult_Medical_Examination", consult_Medical_Examination)
        self.run_section("modify_Medical_Examination", modify_Medical_Examination)
        self.run_section("delete_Medical_Examination", delete_Medical_Examination)
        self.run_section("Add_Specialization", Add_Specialization)
        self.run_section("search_specialization", search_specialization)
        self.run_section(" modify_specialization",  modify_specialization)
        self.run_section("consult_specialization", consult_specialization)
        self.run_section("delete_specialization", delete_specialization)
        self.run_section("Add_medical_summonses", Add_medical_summonses)
        self.run_section("consult_medical_summonses", consult_medical_summonses)
        self.run_section("search_medical_summonses", search_medical_summonses)
        self.run_section("Add_Config_Conges", Add_Config_Conges)
        self.run_section("search_Config_Conges", search_Config_Conges)
        self.run_section("consult_Config_Conges", consult_Config_Conges)
        self.run_section("modify_Config_Conges", modify_Config_Conges)
        self.run_section("delete_Config_Conges", delete_Config_Conges)
        self.run_section("See_Planning_DE_CONGE_ANNUEL", See_Planning_DE_CONGE_ANNUEL)
        self.run_section("See_Planning_DE_CONGE_VALIDER", See_Planning_DE_CONGE_VALIDER)
        self.run_section("Add_Sanction_Type", Add_Sanction_Type)
        self.run_section("search_Sanction_Type", search_Sanction_Type)
        self.run_section("consult_Sanction_Type", consult_Sanction_Type)
        self.run_section("modify_Sanction_Type", modify_Sanction_Type)
        self.run_section("delete_Sanction_Type", delete_Sanction_Type)
        self.run_section("Add_DisciplinaryNote", Add_DisciplinaryNote)
        self.run_section("search_DisciplinaryNote", search_DisciplinaryNote)
        self.run_section("consult_DisciplinaryNote", consult_DisciplinaryNote)
        self.run_section("modify_DisciplinaryNote", modify_DisciplinaryNote)
        self.run_section("delete_DisciplinaryNote", delete_DisciplinaryNote)
        self.run_section("Add_Fault", Add_Fault)
        self.run_section(" search_Fault", search_Fault)
        self.run_section("consult_Fault", consult_Fault)
        self.run_section("modify_Fault", modify_Fault)
        self.run_section("delete_Fault", delete_Fault)
        self.run_section("search_Sanction_list", search_Sanction_list)
        self.run_section("consult_Sanction_list", consult_Sanction_list)
        self.run_section("delete_Sanction_list", delete_Sanction_list)
        self.run_section("Add_Mission_Expenses", Add_Mission_Expenses)
        self.run_section("search_Mission_Expenes", search_Mission_Expenes)
        self.run_section("modify_Mission_Expenes", modify_Mission_Expenes)
        self.run_section("consult_Mission_Expenes", consult_Mission_Expenes)
        self.run_section("delete_Mission_Expenes", delete_Mission_Expenes)
        self.run_section("Add_Mission_Section", Add_Mission_Section)
        self.run_section("search_Mission_Section", search_Mission_Section)
        self.run_section("consult_Mission_Section", consult_Mission_Section)
        self.run_section("modify_Mission_Section", modify_Mission_Section)
        self.run_section("delete_Mission_Section", delete_Mission_Section)
        self.run_section("Add_Mission_CONFIGURATION", Add_Mission_CONFIGURATION)
        self.run_section("search_Mission_CONFIGURATION", search_Mission_CONFIGURATION)
        self.run_section("consult_Mission_CONFIGURATION", consult_Mission_CONFIGURATION)
        self.run_section("modify_Mission_CONFIGURATION", modify_Mission_CONFIGURATION)
        self.run_section("delete_Mission_CONFIGURATION", delete_Mission_CONFIGURATION)
        self.run_section("See_Planning_Validated_Mission", See_Planning_Validated_Mission)
        self.run_section("Add_Training_Level", Add_Training_Level)
        self.run_section("search_Training_Level", search_Training_Level)
        self.run_section("consult_Training_Level", consult_Training_Level)
        self.run_section("modify_Training_Level", modify_Training_Level)
        self.run_section("delete_Training_Level", delete_Training_Level)
        self.run_section("Add_Training_Company", Add_Training_Company)
        self.run_section("Search_Training_Company", Search_Training_Company)
        self.run_section("Consult_Training_Company", Consult_Training_Company)
        self.run_section("Modify_Training_Company", Modify_Training_Company)
        self.run_section("Delete_Training_Company", Delete_Training_Company)
        self.run_section("Add_Type_Formation", Add_Type_Formation)
        self.run_section("search_Type_Formation", search_Type_Formation) 
        self.run_section("consult_Type_Formation", consult_Type_Formation)
        self.run_section("modify_Type_Formation", modify_Type_Formation)
        self.run_section("delete_Type_Formation", delete_Type_Formation)
        self.run_section("Add_Categories_Formation", Add_Categories_Formation)
        self.run_section("search_Categories_Formation", search_Categories_Formation)
        self.run_section("consult_Categories_Formation", consult_Categories_Formation)
        self.run_section("modify_Categories_Formation", modify_Categories_Formation)
        self.run_section("delete_Categories_Formation", delete_Categories_Formation)
        self.run_section("Add_Elemenet_Facturation", Add_Elemenet_Facturation)
        self.run_section("search_Elemenet_Facturation", search_Elemenet_Facturation)
        self.run_section("consult_Elemenet_Facturation", consult_Elemenet_Facturation)
        self.run_section("modify_Elemenet_Facturation", modify_Elemenet_Facturation)
        self.run_section("delete_Elemenet_Facturation", delete_Elemenet_Facturation)
        self.run_section("Add_Evaluation_Criteria", Add_Evaluation_Criteria)
        self.run_section("search_Evaluation_Criteria", search_Evaluation_Criteria)
        self.run_section("consult_Evaluation_Criteria", consult_Evaluation_Criteria)
        self.run_section("modify_Evaluation_Criteria", modify_Evaluation_Criteria)
        self.run_section("delete_Evaluation_Criteria", delete_Evaluation_Criteria)
        self.run_section("Add_Training_Offer", Add_Training_Offer)
        self.run_section("see_Planning_Formation", see_Planning_Formation)


    @classmethod
    def tearDownClass(cls):
        if hasattr(cls, 'driver') and cls.driver:
            cls.driver.quit()
        # ---------- HTML REPORT ----------
        with open(cls.report_file_html, "a", encoding="utf-8") as f:
            f.write("<html><head><title>Test Report</title>")
            f.write("""
            <style>
            body { font-family: Arial, sans-serif; background: #f7f7f7; padding: 20px; }
            .success { color: green; font-weight: bold; }
            .failed { color: red; font-weight: bold; }
            .section { background: white; padding: 15px; margin-bottom: 10px; border-radius: 5px; box-shadow: 0 0 5px #ccc; }
            img { max-width: 600px; border: 1px solid #ccc; border-radius: 5px; }
            </style>
            """)
            f.write("</head><body>")
            f.write(f"<h1>Test Execution Report</h1>")
            f.write(f"<p>Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>")

            for section, status, error, screenshot_name in cls.results:
                css_class = "success" if status == "SUCCESS" else "failed"
                f.write(f"<div class='section'>")
                f.write(f"<h2>{section}</h2>")
                f.write(f"<p class='{css_class}'>Status: {status}</p>")
                if status == "FAILED":
                    f.write(f"<p><b>Error:</b> {error}</p>")
                    if screenshot_name:
                        f.write(f"<img src='{os.path.join('screenshots_' + datetime.now().strftime('%Y%m%d'), screenshot_name)}' alt='Screenshot'>")
                f.write("</div>")

            f.write("</body></html>")

        print(f"\nReports saved to:\n- {cls.report_file_html}")


if __name__ == "__main__":
    unittest.main()
