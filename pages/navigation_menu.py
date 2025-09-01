from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.locators import Locators
from selenium.webdriver.common.action_chains import ActionChains
from utilities.no_data_pop_message import pop_Message

import time

class homePage():
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 1)
        #Profile img
        self.img_profile = Locators.img_profile
        self.img_profile_view_profile = Locators.view_profile
        self.img_profile_disconnect_button = Locators.disconnect_button
        self.img_profile_change_password = Locators.change_password_button
        #AFB img
        self.img_AFB = Locators.img_AFB
        #Alert
        self.alert = Locators.alert_no_data_available
        self.alert_ok_button = Locators.alert_ok_button
        #SIDE BAR
        self.side_bar = "sidebar-nav"

        #MenuOptions

        self.dashboard_icon ='/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[1]/a' 
        #Alert
        self.alert_not_yet_employee = 'alert alert-danger ng-binding'

        ##########GENERAL SETTING
        self.general_setting ='/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[2]/a'
        #sub-menu
        self.company = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[2]/ul/li[1]/a'
        self.setting = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[2]/ul/li[2]/a'
        self.exercise = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[2]/ul/li[3]/a'
        self.currencies = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[2]/ul/li[4]/a'
        self.functions = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[2]/ul/li[5]/a'
        self.grade = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[2]/ul/li[6]/a'
        self.Class = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[2]/ul/li[7]/a'
        self.part_type_ID = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[2]/ul/li[8]/a'
        self.employee_status = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[2]/ul/li[9]/a'
        self.data_loading = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[2]/ul/li[10]/a'
        self.structure = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[2]/ul/li[11]/a'
        #sub-sub-menu
        self.node_type = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[2]/ul/li[11]/ul/li[1]/a'
        self.organization_chat = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[2]/ul/li[11]/ul/li[2]/a'
        self.network = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[2]/ul/li[11]/ul/li[3]/a'
        self.vacancy = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[2]/ul/li[11]/ul/li[4]/a'
        #end-of-sub-sub-menu
        self.BD_extraction = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[2]/ul/li[12]/a'
        #sub-sub-menu
        self.BD_connection = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[2]/ul/li[12]/ul/li[1]/a'
        self.extractions = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[2]/ul/li[12]/ul/li[2]/a'
        #end-of-sub-sub-menu
        self.rest_API = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[2]/ul/li[13]/a'
        #sub-sub-menu
        self.JSON_attribute = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[2]/ul/li[13]/ul/li[1]/a'
        self.ENUM_JSON = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[2]/ul/li[13]/ul/li[2]/a'
        self.object_JSON = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[2]/ul/li[13]/ul/li[3]/a'
        self.JSON_list = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[2]/ul/li[13]/ul/li[4]/a'
        self.JSON_content = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[2]/ul/li[13]/ul/li[5]/a'
        self.rest_source = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[2]/ul/li[13]/ul/li[6]/a'
        #end-of-sub-sub-menu

        #########EVALUATION PARAMETER
        self.evaluation_parameter = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[3]/a'
        #sub-menu
        self.evalution_frequency = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[3]/ul/li[1]/a'
        self.properties = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[3]/ul/li[2]/a'
        self.type_justification = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[3]/ul/li[3]/a'
        self.automatic_type = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[3]/ul/li[4]/a'
        self.nature_of_justification = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[3]/ul/li[5]/a'
        self.criterion = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[3]/ul/li[6]/a'
        self.criteria_by_function = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[3]/ul/li[7]/a'
        self.smoothing_by_Agency = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[3]/ul/li[7]/a'
        self.smoothing_by_employee = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[3]/ul/li[9]/a'
        self.evaluation_report = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[3]/ul/li[10]/a'
        #################

        self.my_operations = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[4]/a'
        ##sub-menu
        self.profile = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[4]/ul/li[1]/a'
        self.objective = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[4]/ul/li[2]/a'
        self.achieveement = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[4]/ul/li[3]/a'
        self.realization_report = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[4]/ul/li[4]/a'
        self.leave_absence_request = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[4]/ul/li[5]/a'
        self.training_request = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[4]/ul/li[6]/a'
        self.mes_session_de_formation = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[4]/ul/li[7]/a'
        self.liste_de_demande_Formation = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[4]/ul/li[8]/a'
        self.disciplinary_note = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[4]/ul/li[9]/a'
        self.sanction = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[4]/ul/li[10]/a'
        self.return_absence = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[4]/ul/li[11]/a'
        self.mission_request = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[4]/ul/li[12]/a'
        self.mission_return_mission = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[4]/ul/li[13]/a'
        self.return_mission = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[4]/ul/li[14]/a'
        self.loan_application = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[4]/ul/li[15]/a'
        self.bulletin = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[4]/ul/li[16]/a'
        self._My_operation_medical_summonses = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[4]/ul/li[17]/a'
        ##end of sub-menu
        ##END OF MY OPERATIONS

        self.job_management = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[5]/a'
        ##################
        self.job_training = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[5]/ul/li[1]/a'
        self.job_diploma = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[5]/ul/li[2]/a'
        self.job_tache = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[5]/ul/li[3]/a'
        self.job_competence = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[5]/ul/li[4]/a'
        self.job_filiere = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[5]/ul/li[5]/a'
        ##end of sub-menu
        ##END OF JOB MANAGEMENT

        self.manager_operation = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[6]/a'
        ##################
        self.Manager_validate_document = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[6]/ul/li[1]/a'
        self.all_document = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[6]/ul/li[2]/a'
        self.global_status_Objectives = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[6]/ul/li[3]/a'
        self.global_state_Completion = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[6]/ul/li[4]/a'
        self.Manager_realization_report = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[6]/ul/li[5]/a'
        self.Manager_disciplinary_note = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[6]/ul/li[6]/a'
        self.Manager_sanction = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[6]/ul/li[7]/a'
        self.effective_return = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[6]/ul/li[8]/a'
        ##end of sub-menu
        ##END OF MANAGER OPERATIONS

        self.hr_operation = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[7]/a'
        ##################
        self.Hr_validate_documents = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[7]/ul/li[1]/a'
        self.Hr_all_doc = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[7]/ul/li[2]/a'
        self.Hr_global_status_objectives = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[7]/ul/li[3]/a'
        self.Hr_global_State_Completion = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[7]/ul/li[4]/a'
        self.expectations_Among_Manager = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[7]/ul/li[5]/a'
        self.Hr_realization_reports = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[7]/ul/li[6]/a'
        self.Hr_realizations_report = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[7]/ul/li[7]/a'
        self.reports = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[7]/ul/li[8]/a'
        self.Hr_disciplinary_note = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[7]/ul/li[9]/a'
        self.Hr_sanction = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[7]/ul/li[10]/a'
        self.Hr_stats_Conges = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[7]/ul/li[11]/a'
        self.Hr_generating_standards_Object = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[7]/ul/li[12]/a'
        self.Hr_Evaluation_summary = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[7]/ul/li[13]/a'
        self.Hr_Statistique_evaluation = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[7]/ul/li[14]/a'
        ##end of sub-menu
        ##END OF HR OPERATION

        self.personal = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[8]/a'
        ##################
        self.Employee = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[8]/ul/li[1]/a'
        self.Bilan_social = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[8]/ul/li[2]/a'
        self.Assignment = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[8]/ul/li[3]/a'
        self.Contract = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[8]/ul/li[4]/a'
        ##end of sub-menu
        ##END OF PERSONAL

        self.recruitement = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[9]/a'
        ###################
        self.Etape_REcrutement = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[9]/ul/li[1]/a'
        self.recruitement_needs = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[9]/ul/li[2]/a'
        self.recruitement_campaigns = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[9]/ul/li[3]/a'
        self.PV_recrutement = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[9]/ul/li[4]/a'
        self.Candidates = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[9]/ul/li[5]/a'
        self.Candidatures = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[9]/ul/li[6]/a'
        self.Posts = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[9]/ul/li[7]/a'
        self.Recruitment_Schedule = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[9]/ul/li[8]/a'
        ##end of sub-menu
        ##END OF RECRUITEMENT

        self.administration = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[10]/a'
        ######################
        self.Derogations = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[10]/ul/li[1]/a'
        self.reset_documents = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[10]/ul/li[2]/a'
        self.useer_management = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[10]/ul/li[3]/a'
        #sub-sub-menu
        self.user_sub_profile = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[10]/ul/li[3]/ul/li[1]/a'
        self.user_sub_Level = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[10]/ul/li[3]/ul/li[2]/a'
        self.user_sub_users = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[10]/ul/li[3]/ul/li[3]/a'
        self.user_sub_authorizations = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[10]/ul/li[3]/ul/li[4]/a'
        self.user_sub_session = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[10]/ul/li[3]/ul/li[5]/a'
        #end-of-sub-sub-menu
        self.Language = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[10]/ul/li[4]/a'
        self.Country = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[10]/ul/li[5]/a'
        ##end of sub-menu
        ##END OF ADMINISTRATION

        self.payroll = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[11]/a'
        #########################
        self.period = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[11]/ul/li[1]/a'
        self.groupes_rubrique = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[11]/ul/li[2]/a'
        self.payroll_functions = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[11]/ul/li[3]/a'
        self.heading = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[11]/ul/li[4]/a'
        self.calculate = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[11]/ul/li[5]/a'
        self.employee_days_allocation = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[11]/ul/li[6]/a'
        self.paie_inverse = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[11]/ul/li[7]/a'
        self.reason_for_separation = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[11]/ul/li[8]/a'
        self.end_of_relationship = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[11]/ul/li[9]/a'
        self.payroll_dashboard = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[11]/ul/li[10]/a'
        self.analysis_in_progress = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[11]/ul/li[11]/a'
        self.payroll_bulletins = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[11]/ul/li[12]/a'
        self.payroll_generationDipeMagnetic = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[11]/ul/li[13]/a'
        self.payroll_settings = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[11]/ul/li[14]/a'
        self.payroll_salary_review = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[11]/ul/li[15]/a'
        self.payroll_report = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[11]/ul/li[16]/a'
        self.payroll_generate_contribution_doc = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[11]/ul/li[17]/a'
        ##end of sub-menu
        ##END OF PAYROLL

        self.Accounting = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[12]/a'
        #########################
        self.chapter = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[12]/ul/li[1]/a'
        self.agaency_accounts = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[12]/ul/li[2]/a'
        self.liaison_account = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[12]/ul/li[3]/a'
        self.logging_topics = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[12]/ul/li[4]/a'
        self.employee_account_type = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[12]/ul/li[5]/a'
        self.Accounting_entries = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[12]/ul/li[6]/a'
        ##end of sub-menu
        ##END OF ACCOUNTING

        self.loan_management = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[13]/a'
        #########################
        self.Type_of_loan = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[13]/ul/li[1]/a'
        self.Loan_list = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[13]/ul/li[2]/a'
        self.List_actions_pret = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[13]/ul/li[3]/a'
        ##end of sub-menu
        ##END OF LOAN MANAGEMENT

        self.ocupational_medicine = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[14]/a'
        #########################
        self.doctors = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[14]/ul/li[1]/a'
        self.Hospitals = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[14]/ul/li[2]/a'
        self.Analysis_laboratories = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[14]/ul/li[3]/a'
        self.Type_visit = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[14]/ul/li[4]/a'
        self.medical_examinations = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[14]/ul/li[5]/a'
        self.specialization = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[14]/ul/li[6]/a'
        self.medical_summones = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[14]/ul/li[7]/a'
        ##end of sub-menu
        ##END OF OCCUPATIONAL MEDICINE

        self.absence_management = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[15]/a'
        #######################
        self.configuration_conge = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[15]/ul/li[1]/a'
        self.planning_conges_annuels = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[15]/ul/li[2]/a'
        self.planning_conges_valides = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[15]/ul/li[3]/a'
        self.absence_list = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[15]/ul/li[4]/a'
        ##end of sub-menu
        ##END OF ABSENCE MANAGEMENT

        self.sanction_management = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[16]/a'
        #######################
        self.type_sanction = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[16]/ul/li[1]/a'
        self.disciplinary_note_type = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[16]/ul/li[2]/a'
        self.fault = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[16]/ul/li[3]/a'
        self.sanction_list = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[16]/ul/li[4]/a'
        ##end of sub-menu
        ##END OF SANCTION MANAGEMENT

        self.mission_management = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[17]/a'
        ########################
        self.mission_expenses = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[17]/ul/li[1]/a'
        self.mission_sections = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[17]/ul/li[2]/a'
        self.mission_config = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[17]/ul/li[3]/a'
        self.planning_validated_mission = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[17]/ul/li[4]/a'
        ##end of sub-menu
        ##END OF MISSION MANAGEMENT

        self.training_management = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[18]/a'
        ########################
        self.training_level = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[18]/ul/li[1]/a'
        self.training_company = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[18]/ul/li[2]/a'
        self.type_formation = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[18]/ul/li[3]/a'
        self.categorie_formation = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[18]/ul/li[4]/a'
        self.element_facturation = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[18]/ul/li[5]/a'
        self.evaluation_criteria = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[18]/ul/li[6]/a'
        self.training_offer = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[18]/ul/li[7]/a'
        self.training_session = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[18]/ul/li[8]/a'
        self.besoin_formation = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[18]/ul/li[9]/a'
        self.planning_formation = '/html/body/ui-view/div[2]/div[1]/div/nav/ul/li[18]/ul/li[10]/a'
        ##end of sub-menu
        ##END OF TRAINING MANAGEMENT

        self.popup_handler = pop_Message(driver)

#########CLICK AFB IMG
    def click_img_AFB(self):
        element = self.wait.until(EC.element_to_be_clickable((By.CLASS_NAME, self.img_AFB)))
        element.click()
#########CLICK IMG PROFILE
    def click_img_profile(self):
        element = self.wait.until(EC.element_to_be_clickable((By.XPATH, self.img_profile)))
        element.click()
####### SUB-MENU
    def click_img_profile_view_profile(self):
        self.click_img_profile()
        element = self.wait.until(EC.element_to_be_clickable((By.XPATH, self.img_profile_view_profile)))
        element.click()
    
    def Disconnect_from_System(self):
        self.click_img_profile()
        element = self.wait.until(EC.element_to_be_clickable((By.XPATH, self.img_profile_disconnect_button)))
        element.click()
    
    def click_change_password(self):
        self.click_img_profile()
        element = self.wait.until(EC.element_to_be_clickable((By.XPATH, self.img_profile_change_password)))
        element.click()

###########END OF OPERATIONS

#######Slide bar
    def slide_sidebar_to_find_element(self, xpath, max_attempts=20, scroll_amount=200):
        """
        Scrolls down the sidebar to find and click the target element.
        """
        self.side_bar = "sidebar-nav"

        try:
            sidebar = self.wait.until(EC.presence_of_element_located((By.CLASS_NAME, self.side_bar)))
            actions = ActionChains(self.driver)
            actions.move_to_element(sidebar).perform()

            for attempt in range(max_attempts):
                try:
                    element = self.wait.until(EC.element_to_be_clickable((By.XPATH, xpath)))
                    self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
                    element.click()
                    self.popup_handler.check_and_handle_popup()
                    return
                except:
                    self.driver.execute_script("arguments[0].scrollBy(0, arguments[1]);", sidebar, scroll_amount)

            raise Exception(f"Element not found after {max_attempts} scroll attempts: {xpath}")

        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            raise Exception(f"Error in sidebar scrolling: {str(e)}")

    
    def click_dashboard(self):
        element = self.wait.until(EC.element_to_be_clickable((By.XPATH, self.dashboard_icon)))
        element.click()

    def click_general_setting(self):
        self.wait.until(EC.presence_of_element_located((By.XPATH, self.general_setting))).click()
 ##CLICK ON SUB MENU OF GENERAL SETTING       
    def click_company(self):
        self.click_general_setting()
        self.popup_handler.check_and_handle_popup() 
        self.slide_sidebar_to_find_element(self.company)
        self.popup_handler.check_and_handle_popup()
    
    def click_settings(self):
        self.slide_sidebar_to_find_element(self.setting)
        self.popup_handler.check_and_handle_popup()

    def click_excerses(self):
        self.slide_sidebar_to_find_element(self.exercise)   
        self.popup_handler.check_and_handle_popup()

    def click_currencies(self):
        self.slide_sidebar_to_find_element(self.currencies)
        self.popup_handler.check_and_handle_popup()

    def click_functions(self):
        self.slide_sidebar_to_find_element(self.functions)
        self.popup_handler.check_and_handle_popup()

    def click_grade(self):
        self.slide_sidebar_to_find_element(self.grade)
        self.popup_handler.check_and_handle_popup()
    
    def click_class(self):
        self.slide_sidebar_to_find_element(self.Class)
        self.popup_handler.check_and_handle_popup()
    
    def click_part_type_ID(self):
        self.slide_sidebar_to_find_element(self.part_type_ID)
        self.popup_handler.check_and_handle_popup()

    def click_data_loading(self):
        self.slide_sidebar_to_find_element(self.data_loading)
        self.popup_handler.check_and_handle_popup()

    def click_employee_status(self):
        self.slide_sidebar_to_find_element(self.employee_status)
        self.popup_handler.check_and_handle_popup()

    def click_structure(self):
        self.slide_sidebar_to_find_element(self.structure)
        self.popup_handler.check_and_handle_popup()
##CLICK ON SUB MENU OF GENERAL SETTING  - STRUCTURE SUB MENU
    def click_node_type(self):
        self.click_structure()
        self.slide_sidebar_to_find_element(self.node_type)
        self.popup_handler.check_and_handle_popup()

    def click_organization_chart(self):
        self.slide_sidebar_to_find_element(self.organization_chat)
        self.popup_handler.check_and_handle_popup()

    def click_network(self):
        self.slide_sidebar_to_find_element(self.network)
        self.popup_handler.check_and_handle_popup()

    def click_vacancy(self):
        self.slide_sidebar_to_find_element(self.vacancy)
        self.popup_handler.check_and_handle_popup()
##END OF SUB MENU OF GENERAL SETTING  - STRUCTURE SUB MENU

    def click_BD_extraction(self):
        self.slide_sidebar_to_find_element(self.BD_extraction)
##CLICK ON SUB MENU OF GENERAL SETTING  - BD EXTRACTION
    def click_BD_connections(self):
        self.slide_sidebar_to_find_element(self.BD_connection)
        self.popup_handler.check_and_handle_popup()

    def click_extractions(self):
        self.slide_sidebar_to_find_element(self.BD_extraction)
        self.popup_handler.check_and_handle_popup()
##END OF SUB MENU OF GENERAL SETTING  - BD EXTRACTION

    def click_rest_API(self):
        self.slide_sidebar_to_find_element(self.rest_API)
        self.popup_handler.check_and_handle_popup()
##CLICK ON SUB MENU OF GENERAL SETTING  - RESR API's
    def click_JSON_attributes(self):
        self.click_rest_API()
        self.slide_sidebar_to_find_element(self.JSON_attribute)
        self.popup_handler.check_and_handle_popup()
    
    def click_ENUM_JSON(self):
        self.slide_sidebar_to_find_element(self.ENUM_JSON)
        self.popup_handler.check_and_handle_popup()

    def click_OBJECT_JSON(self):
        self.slide_sidebar_to_find_element(self.object_JSON)
        self.popup_handler.check_and_handle_popup()

    def click_JSON_LIST(self):
        self.slide_sidebar_to_find_element(self.JSON_list)
        self.popup_handler.check_and_handle_popup()
        

    def click_JSON_CONTENT(self):
        self.slide_sidebar_to_find_element(self.JSON_content)
        self.popup_handler.check_and_handle_popup()

    def click_rest_sources(self):
        self.slide_sidebar_to_find_element(self.rest_source)
        self.popup_handler.check_and_handle_popup()
##END OF SUB MENU OF GENERAL SETTING  - BD EXTRACTION
#END OF GENERAL SETTING SUB MENU


#CLICK ON EVALUTION PARAMETER
    def click_evaluation_parameter(self):
        self.slide_sidebar_to_find_element(self.evaluation_parameter)
#CLICK ON EVALUTION PARAMETER - SUB MENU
    def click_evaluation_frequency(self):
        self.click_evaluation_parameter()
        self.slide_sidebar_to_find_element(self.evalution_frequency)
    
    def click_properties(self):
        self.slide_sidebar_to_find_element(self.properties)
        self.popup_handler.check_and_handle_popup()
    
    def click_type_justification(self):
        self.slide_sidebar_to_find_element(self.type_justification)
        self.popup_handler.check_and_handle_popup()
    
    def click_automatic_type(self):
        self.slide_sidebar_to_find_element(self.automatic_type)
        self.popup_handler.check_and_handle_popup()
    
    def click_nature_justification(self):
        self.slide_sidebar_to_find_element(self.nature_of_justification)
        self.popup_handler.check_and_handle_popup()
    
    def click_criterion(self):
        self.slide_sidebar_to_find_element(self.criterion)
        self.popup_handler.check_and_handle_popup()

    def click_criteria_function(self):
        self.slide_sidebar_to_find_element(self.criteria_by_function)
        self.popup_handler.check_and_handle_popup()

    def click_smoothing_Agency(self):
        self.slide_sidebar_to_find_element(self.smoothing_by_Agency)
        self.popup_handler.check_and_handle_popup()
    
    def click_smoothing_Employee(self):
        self.slide_sidebar_to_find_element(self.smoothing_by_employee)
        self.popup_handler.check_and_handle_popup()

    def click_evaluation_report(self):
        self.slide_sidebar_to_find_element(self.evaluation_report)
        self.popup_handler.check_and_handle_popup()
#END OF SUB-MENU
#END OF EVALUATION PARAMETER


#CLICK MY OPERATION
    def click_my_operations(self):
        self.slide_sidebar_to_find_element(self.my_operations)
#CLICK ON MY OPERATION - SUB - MENU 
    def click_profile(self):
        self.click_my_operations()
        self.popup_handler.check_and_handle_popup()
        self.slide_sidebar_to_find_element(self.profile)
        self.popup_handler.check_and_handle_popup()
    
    def click_objectives(self):
        self.slide_sidebar_to_find_element(self.objective)
        self.popup_handler.check_and_handle_popup()
    
    def click_achievement(self):
        self.slide_sidebar_to_find_element(self.achieveement)
        self.popup_handler.check_and_handle_popup()
    
    def click_realisation_Reports(self):
        self.slide_sidebar_to_find_element(self.realization_report)
        self.popup_handler.check_and_handle_popup()
    
    def click_leave_or_absence_req(self):
        self.slide_sidebar_to_find_element(self.leave_absence_request)
        self.popup_handler.check_and_handle_popup()
    
    def click_training_req(self):
        self.slide_sidebar_to_find_element(self.training_request)
        self.popup_handler.check_and_handle_popup()
    
    def click_Mes_Session_Formation(self):
        self.slide_sidebar_to_find_element(self.mes_session_de_formation)
        self.popup_handler.check_and_handle_popup()
    
    def click_Liste_de_Demande_Formation(self):
        self.slide_sidebar_to_find_element(self.liste_de_demande_Formation)
        self.popup_handler.check_and_handle_popup()
    
    def click_disciplinary_note(self):
        self.slide_sidebar_to_find_element(self.disciplinary_note)
        self.popup_handler.check_and_handle_popup()

    def click_sanction(self):
        self.slide_sidebar_to_find_element(self.sanction)
        self.popup_handler.check_and_handle_popup()

    def click_RETURN_ABSENCE(self):
        self.slide_sidebar_to_find_element(self.return_absence)
        self.popup_handler.check_and_handle_popup()
    
    def click_Mission_req(self):
        self.slide_sidebar_to_find_element(self.mission_request)
        self.popup_handler.check_and_handle_popup()
    
    def click_return_mission(self):
        self.slide_sidebar_to_find_element(self.return_mission)
        self.popup_handler.check_and_handle_popup()
    
    def click_loadn_application(self):
        self.slide_sidebar_to_find_element(self.loan_application)
        self.popup_handler.check_and_handle_popup()
    
    def click_bulletins(self):
        self.slide_sidebar_to_find_element(self.bulletin)
        self.popup_handler.check_and_handle_popup()

    def click_Medical_summonses(self):
        self.slide_sidebar_to_find_element(self._My_operation_medical_summonses)
        self.popup_handler.check_and_handle_popup()
#END OF SUB-MENU 
#END OF MY OPERATION


#CLICK JOB MANAGEMENT
    def click_job_management(self):
        self.slide_sidebar_to_find_element(self.job_management)
#CLICK ON JOB MANAGEMENT - SUB - MENU 
    def click_job_training(self):
        self.click_job_management()
        self.popup_handler.check_and_handle_popup()
        self.slide_sidebar_to_find_element(self.job_training)
        self.popup_handler.check_and_handle_popup()

    def click_job_diploma(self):
        self.slide_sidebar_to_find_element(self.job_diploma)
        self.popup_handler.check_and_handle_popup()
    
    def click_job_tache(self):
        self.slide_sidebar_to_find_element(self.job_tache)
        self.popup_handler.check_and_handle_popup()
    
    def click_job_competence(self):
        self.slide_sidebar_to_find_element(self.job_competence)
        self.popup_handler.check_and_handle_popup()
    
    def click_job_filliere(self):
        self.slide_sidebar_to_find_element(self.job_filiere)
        self.popup_handler.check_and_handle_popup()
#END OF SUB-MENU 
#END OF JOB MANAGEMENT



#CLICK MANAGER OPERATIONS
    def click_management_operation(self):
        self.slide_sidebar_to_find_element(self.manager_operation)
#CLICK ON SUB MENU
    def click_Manager_Valide_document(self):
        self.click_management_operation()
        self.popup_handler.check_and_handle_popup()
        self.slide_sidebar_to_find_element(self.Manager_validate_document)
        self.popup_handler.check_and_handle_popup()
    
    def click_All_document(self):
        self.slide_sidebar_to_find_element(self.all_document)
        self.popup_handler.check_and_handle_popup()
    
    def click_global_status_objectives(self):
        self.slide_sidebar_to_find_element(self.global_status_Objectives)
        self.popup_handler.check_and_handle_popup()
    
    def click_global_state_Completion(self):
        self.slide_sidebar_to_find_element(self.global_state_Completion)
        self.popup_handler.check_and_handle_popup()
    
    def click_Manager_realization(self):
        self.slide_sidebar_to_find_element(self.Manager_realization_report)
        self.popup_handler.check_and_handle_popup()
    
    def click_Manager_disciplinary_note(self):
        self.slide_sidebar_to_find_element(self.Manager_disciplinary_note)
        self.popup_handler.check_and_handle_popup()

    def click_Manager_sanction(self):
        self.slide_sidebar_to_find_element(self.Manager_sanction)
        self.popup_handler.check_and_handle_popup()

    def click_Manager_effective_return(self):
        self.slide_sidebar_to_find_element(self.effective_return)
        self.popup_handler.check_and_handle_popup()
#END OF SUB-MENU 
#END OF MANAGER OPERATIONS


#CLICH ON HR OPERATION
    def click_hr_operation(self):
        self.slide_sidebar_to_find_element(self.hr_operation)
#CLICK ON SUB-MENU
    def click_hr_operation(self):
        self.click_hr_operation()
        self.popup_handler.check_and_handle_popup()
        self.slide_sidebar_to_find_element(self.Hr_validate_documents)
        self.popup_handler.check_and_handle_popup()
    
    def click_hr_all_document(self):
        self.slide_sidebar_to_find_element(self.Hr_all_doc)
        self.popup_handler.check_and_handle_popup()
    
    def click_hr_global_status_ojectives(self):
        self.slide_sidebar_to_find_element(self.Hr_global_status_objectives)
        self.popup_handler.check_and_handle_popup()
    
    def click_hr_global_state_Completion(self):
        self.slide_sidebar_to_find_element(self.Hr_global_State_Completion)
        self.popup_handler.check_and_handle_popup()
    
    def click_expectation_among_manager(self):
        self.slide_sidebar_to_find_element(self.expectations_Among_Manager)
        self.popup_handler.check_and_handle_popup()
    
    def click_hr_realization_reports(self):
        self.slide_sidebar_to_find_element(self.Hr_realization_reports)
        self.popup_handler.check_and_handle_popup()
    
    def click_hr_realization_reports(self):
        self.slide_sidebar_to_find_element(self.Hr_realizations_report)
        self.popup_handler.check_and_handle_popup()

    
    def click_hr_realization_reports(self):
        self.slide_sidebar_to_find_element(self.reports)
        self.popup_handler.check_and_handle_popup()
    
    def click_hr_disciplinary_note(self):
        self.slide_sidebar_to_find_element(self.Hr_disciplinary_note)
        self.popup_handler.check_and_handle_popup()
    
    def click_hr_sanction(self):
        self.slide_sidebar_to_find_element(self.Hr_sanction)
        self.popup_handler.check_and_handle_popup()
    
    def click_hr_stats_Conges(self):
        self.slide_sidebar_to_find_element(self.Hr_stats_Conges)
        self.popup_handler.check_and_handle_popup()

    def click_hr_generating_Standard_Objectives(self):
        self.slide_sidebar_to_find_element(self.Hr_generating_standards_Object)
        self.popup_handler.check_and_handle_popup()

    def click_hr_Evaluation_Summary(self):
        self.slide_sidebar_to_find_element(self.Hr_Evaluation_summary)
        self.popup_handler.check_and_handle_popup()
    
    def click_hr_statistique_Evaluation(self):
        self.slide_sidebar_to_find_element(self.Hr_Statistique_evaluation)
        self.popup_handler.check_and_handle_popup()
#END OF SUB-MENU 
#END OF HR OPERATION


#CLICK PERSONAL
    def click_personal(self):
        self.slide_sidebar_to_find_element(self.personal)
#CLICK SUB-MENU 
    def click_Employee(self):
        self.click_personal()
        self.popup_handler.check_and_handle_popup()
        self.slide_sidebar_to_find_element(self.Employee)
        self.popup_handler.check_and_handle_popup()

    def click_Bilan_social(self):
        self.slide_sidebar_to_find_element(self.Bilan_social)
        self.popup_handler.check_and_handle_popup()

    def click_Assignment(self):
        self.slide_sidebar_to_find_element(self.Assignment)
        self.popup_handler.check_and_handle_popup()

    def click_Contract(self):
        self.slide_sidebar_to_find_element(self.Contract)
        self.popup_handler.check_and_handle_popup()
#END OF SUB-MENU 
#END OF PERSONAL


#CLICK RECRUITEMENT
    def click_recruitement(self):
        self.slide_sidebar_to_find_element(self.recruitement)
#CLICK SUB-MENU 
    def click_Etape_Recrutement(self):
        self.click_recruitement()
        self.popup_handler.check_and_handle_popup()
        self.slide_sidebar_to_find_element(self.Etape_REcrutement)
        self.popup_handler.check_and_handle_popup()

    def click_Recruitement_needs(self):
        self.slide_sidebar_to_find_element(self.recruitement_needs)
        self.popup_handler.check_and_handle_popup()
    
    def click_recruitement_campaigns(self):
        self.slide_sidebar_to_find_element(self.recruitement_campaigns)
        self.popup_handler.check_and_handle_popup()

    def click_PV_recruitement(self):
        self.slide_sidebar_to_find_element(self.PV_recrutement)
        self.popup_handler.check_and_handle_popup()

    def click_Candidates(self):
        self.slide_sidebar_to_find_element(self.Candidates)
        self.popup_handler.check_and_handle_popup()

    def click_Candidatures(self):
        self.slide_sidebar_to_find_element(self.Candidatures)
        self.popup_handler.check_and_handle_popup()

    def click_Posts(self):
        self.slide_sidebar_to_find_element(self.Posts)
        self.popup_handler.check_and_handle_popup()

    def click_Recruitment_Schedule(self):
        self.slide_sidebar_to_find_element(self.Recruitment_Schedule)
        self.popup_handler.check_and_handle_popup()
#END OF SUB-MENU 
#END OF RECRUITEMENT


#CLICK ADMINISTRATION
    def click_administration(self):
        self.slide_sidebar_to_find_element(self.administration)
#SUB-MENU
    def click_Derogation(self):
        self.click_administration()
        self.popup_handler.check_and_handle_popup()
        self.slide_sidebar_to_find_element(self.Derogations)
        self.popup_handler.check_and_handle_popup()

    def click_Reset_doc(self):
        self.slide_sidebar_to_find_element(self.reset_documents)
        self.popup_handler.check_and_handle_popup()

#CLICK USERRMANAGEMENT
    def click_user_management(self):
        self.slide_sidebar_to_find_element(self.useer_management)
        self.popup_handler.check_and_handle_popup()
#ENTER SUB SUB - MENU
    def click_user_sub_profile(self):
        self.click_user_management()
        self.popup_handler.check_and_handle_popup()
        self.slide_sidebar_to_find_element(self.user_sub_profile)
        self.popup_handler.check_and_handle_popup()
    def click_user_sub_Level(self):
        self.slide_sidebar_to_find_element(self.user_sub_Level)
        self.popup_handler.check_and_handle_popup()
    def click_user_sub_users(self):
        self.slide_sidebar_to_find_element(self.user_sub_users)
        self.popup_handler.check_and_handle_popup()
    def click_user_sub_authorizations(self):
        self.slide_sidebar_to_find_element(self.user_sub_authorizations)
        self.popup_handler.check_and_handle_popup()
    def click_user_sub_sessions(self):
        self.slide_sidebar_to_find_element(self.user_sub_session)
        self.popup_handler.check_and_handle_popup()
#END OF SUB SUB-MENU 

    def click_Language(self):
        self.slide_sidebar_to_find_element(self.Language)
        self.popup_handler.check_and_handle_popup()

    def click_Country(self):
        self.slide_sidebar_to_find_element(self.Country)
        self.popup_handler.check_and_handle_popup()
#END OF SUB-MENU 
#END OF ADMINISTRATION


#CLICK PAYROLL
    def click_payroll(self):
        self.slide_sidebar_to_find_element(self.payroll)
#SUB-MENU
    def click_period(self):
        self.click_payroll()
        self.popup_handler.check_and_handle_popup()
        self.slide_sidebar_to_find_element(self.period)
        self.popup_handler.check_and_handle_popup()
    
    def click_groupes_rubrique(self):
        self.slide_sidebar_to_find_element(self.groupes_rubrique)
        self.popup_handler.check_and_handle_popup()
    
    def click_payroll_functions(self):
        self.slide_sidebar_to_find_element(self.payroll_functions)
        self.popup_handler.check_and_handle_popup()

    def click_heading(self):
        self.slide_sidebar_to_find_element(self.heading)
        self.popup_handler.check_and_handle_popup()
    
    def click_calculate(self):
        self.slide_sidebar_to_find_element(self.calculate)
        self.popup_handler.check_and_handle_popup()

    def click_employee_days_allocation(self):
        self.slide_sidebar_to_find_element(self.employee_days_allocation)
        self.popup_handler.check_and_handle_popup()

    def click_paie_inverse(self):
        self.slide_sidebar_to_find_element(self.paie_inverse)
        self.popup_handler.check_and_handle_popup()

    def click_reason_for_separation(self):
        self.slide_sidebar_to_find_element(self.reason_for_separation)
        self.popup_handler.check_and_handle_popup()

    def click_end_of_relationship(self):
        self.slide_sidebar_to_find_element(self.end_of_relationship)
        self.popup_handler.check_and_handle_popup()

    def click_payroll_dashboard(self):
        self.slide_sidebar_to_find_element(self.payroll_dashboard)
        self.popup_handler.check_and_handle_popup()

    def click_analysis_in_progress(self):
        self.slide_sidebar_to_find_element(self.analysis_in_progress)
        self.popup_handler.check_and_handle_popup()

    def click_bulletin(self):
        self.slide_sidebar_to_find_element(self.bulletin)
        self.popup_handler.check_and_handle_popup()

    def click_payroll_generationDipeMagnetic(self):
        self.slide_sidebar_to_find_element(self.payroll_generationDipeMagnetic)
        self.popup_handler.check_and_handle_popup()

    def click_payroll_settings(self):
        self.slide_sidebar_to_find_element(self.payroll_settings)
        self.popup_handler.check_and_handle_popup()

    def click_payroll_salary_review(self):
        self.slide_sidebar_to_find_element(self.payroll_salary_review)
        self.popup_handler.check_and_handle_popup()

    def click_payroll_report(self):
        self.slide_sidebar_to_find_element(self.payroll_report)
        self.popup_handler.check_and_handle_popup()

    def click_payroll_generate_contribution_doc(self):
        self.slide_sidebar_to_find_element(self.payroll_generate_contribution_doc)
        self.popup_handler.check_and_handle_popup()
#END OF SUB-MENU 
#END OF PAYROLL


#CLICK ACCOUNTING
    def click_Accounting(self):
        self.slide_sidebar_to_find_element(self.Accounting)
#SUB-MENU
    def click_chapter(self):
        self.click_Accounting()
        self.popup_handler.check_and_handle_popup()
        self.slide_sidebar_to_find_element(self.chapter)
        self.popup_handler.check_and_handle_popup()

    def click_agency_accounts(self):
        self.slide_sidebar_to_find_element(self.agaency_accounts)
        self.popup_handler.check_and_handle_popup()

    def click_liaison_account(self):
        self.slide_sidebar_to_find_element(self.liaison_account)
        self.popup_handler.check_and_handle_popup()

    def click_logging_topics(self):
        self.slide_sidebar_to_find_element(self.logging_topics)
        self.popup_handler.check_and_handle_popup()
    
    def click_employee_account_type(self):
        self.slide_sidebar_to_find_element(self.employee_account_type)
        self.popup_handler.check_and_handle_popup()

    def click_Accounting_entries(self):
        self.slide_sidebar_to_find_element(self.Accounting_entries)
        self.popup_handler.check_and_handle_popup()
#END OF SUB-MENU 
#END OF ACCOUNTING


#CLICK LOAN MANAGEMENT
    def click_loan_management(self):
        self.slide_sidebar_to_find_element(self.loan_management)
#SUB-MENU
    def click_Type_of_loan(self):
        self.click_loan_management()
        self.popup_handler.check_and_handle_popup()
        self.slide_sidebar_to_find_element(self.Type_of_loan)
        self.popup_handler.check_and_handle_popup()

    def click_Loan_list(self):
        self.slide_sidebar_to_find_element(self.Loan_list)
        self.popup_handler.check_and_handle_popup()

    def click_List_actions_pret(self):
        self.slide_sidebar_to_find_element(self.List_actions_pret)
        self.popup_handler.check_and_handle_popup()
#END OF SUB-MENU 
#END OF LOAN MANAGEMENT


#CLICK OCCUPATIONAL MEDICINE
    def click_occupational_medicine(self):
        self.slide_sidebar_to_find_element(self.ocupational_medicine)
#SUB-MENU
    def click_doctors(self):
        self.click_occupational_medicine()
        self.popup_handler.check_and_handle_popup()
        self.slide_sidebar_to_find_element(self.doctors)
        self.popup_handler.check_and_handle_popup()

    def click_Hospitals(self):
        self.slide_sidebar_to_find_element(self.Hospitals)
        self.popup_handler.check_and_handle_popup()

    def click_Analysis_laboratories(self):
        self.slide_sidebar_to_find_element(self.Analysis_laboratories)
        self.popup_handler.check_and_handle_popup()
    
    def click_Type_visit(self):
        self.slide_sidebar_to_find_element(self.Type_visit)
        self.popup_handler.check_and_handle_popup()

    def click_medical_examinations(self):
        self.slide_sidebar_to_find_element(self.medical_examinations)
        self.popup_handler.check_and_handle_popup()

    def click_specialization(self):
        self.slide_sidebar_to_find_element(self.specialization)
        self.popup_handler.check_and_handle_popup()

    def click_medical_summones(self):
        self.slide_sidebar_to_find_element(self.medical_summones)
        self.popup_handler.check_and_handle_popup()
#END OF SUB-MENU 
#END OF OCCUPATIONAL MEDICINE


#CLICK ABSENCE MANAGEMENT
    def click_absence_management(self):
        self.slide_sidebar_to_find_element(self.absence_management)
#SUB-MENU
    def click_configuration_conge(self):
        self.click_absence_management()
        self.popup_handler.check_and_handle_popup()
        self.slide_sidebar_to_find_element(self.configuration_conge)
        self.popup_handler.check_and_handle_popup()

    def click_planning_conges_annuels(self):
        self.slide_sidebar_to_find_element(self.planning_conges_annuels)
        self.popup_handler.check_and_handle_popup()

    def click_planning_conges_valides(self):
        self.slide_sidebar_to_find_element(self.planning_conges_valides)
        self.popup_handler.check_and_handle_popup()

    def click_absence_list(self):
        self.slide_sidebar_to_find_element(self.absence_list)
        self.popup_handler.check_and_handle_popup()
#END OF SUB-MENU 
#END OF ABSENCE MANAGEMENT


#CLICK SANCTION MANAGEMENT
    def click_sanction_management(self):
        self.slide_sidebar_to_find_element(self.sanction_management)
#SUB-MENU
    def click_type_sanction(self):
        self.click_sanction_management()
        self.popup_handler.check_and_handle_popup()
        self.slide_sidebar_to_find_element(self.type_sanction)
        self.popup_handler.check_and_handle_popup()

    def click_disciplinary_note_type(self):
        self.slide_sidebar_to_find_element(self.disciplinary_note_type)
        self.popup_handler.check_and_handle_popup()

    def click_fault(self):
        self.slide_sidebar_to_find_element(self.fault)
        self.popup_handler.check_and_handle_popup()

    def click_sanction_list(self):
        self.slide_sidebar_to_find_element(self.sanction_list)
        self.popup_handler.check_and_handle_popup()
#END OF SUB-MENU 
#END OF SANCTION MANAGEMENT  


#CLICK MISSION MANAGEMENT
    def click_mission_management(self):
        self.popup_handler.check_and_handle_popup()
        self.slide_sidebar_to_find_element(self.mission_management)
        self.popup_handler.check_and_handle_popup()
#SUB-MENU
    def click_mission_expenses(self):
        self.click_mission_management()
        self.popup_handler.check_and_handle_popup()
        self.slide_sidebar_to_find_element(self.mission_expenses)
        self.popup_handler.check_and_handle_popup()

    def click_mission_sections(self):
        self.slide_sidebar_to_find_element(self.mission_sections)
        self.popup_handler.check_and_handle_popup()

    def click_mission_config(self):
        self.slide_sidebar_to_find_element(self.mission_config)
        self.popup_handler.check_and_handle_popup()
        
    def click_planning_validated_mission(self):
        self.slide_sidebar_to_find_element(self.planning_validated_mission)
        self.popup_handler.check_and_handle_popup()
#END OF SUB-MENU 
#END OF MISSION MANAGEMENT


#CLICK TRAINING MANAGEMENT
    def click_training_management(self):
        self.slide_sidebar_to_find_element(self.training_management)
#SUB-MENU
    def click_training_level(self):
        self.click_training_management()
        self.popup_handler.check_and_handle_popup()
        self.slide_sidebar_to_find_element(self.training_level)
        self.popup_handler.check_and_handle_popup()

    def click_training_company(self):
        self.slide_sidebar_to_find_element(self.training_company)
        self.popup_handler.check_and_handle_popup()

    def click_type_formation(self):
        self.slide_sidebar_to_find_element(self.type_formation)
        self.popup_handler.check_and_handle_popup()

    def click_categorie_formation(self):
        self.slide_sidebar_to_find_element(self.categorie_formation)
        self.popup_handler.check_and_handle_popup()

    def click_element_facturation(self):
        self.slide_sidebar_to_find_element(self.element_facturation)
        self.popup_handler.check_and_handle_popup()
    
    def click_evaluation_criteria(self):
        self.slide_sidebar_to_find_element(self.evaluation_criteria)
        self.popup_handler.check_and_handle_popup()

    def click_training_offer(self):
        self.slide_sidebar_to_find_element(self.training_offer)
        self.popup_handler.check_and_handle_popup()

    def click_training_session(self):
        self.slide_sidebar_to_find_element(self.training_session)
        self.popup_handler.check_and_handle_popup()
     
    def click_besoin_formation(self):
        self.slide_sidebar_to_find_element(self.besoin_formation)
        self.popup_handler.check_and_handle_popup()

    def click_planning_formation(self):
        self.slide_sidebar_to_find_element(self.planning_formation)
        self.popup_handler.check_and_handle_popup()
#END OF SUB-MENU 
#END OF TRAINING MANAGEMENT