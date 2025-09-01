import sys
import os
import unittest
from datetime import datetime

import traceback

from selenium import webdriver

# Add the parent directory (project root) to Python path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Page imports
from pages.loginPage import *
from pages.navigation_menu import homePage 
from pages.My_Operations.Profile_page import img_view_profile_page     


class MyOperationsTest(unittest.TestCase):

    results = []
    @classmethod
    def setUpClass(cls):
        cls.driver = webdriver.Chrome()
        cls.driver.maximize_window()
        cls.driver.implicitly_wait(Locators.attent)
        cls.driver.implicitly_wait(Locators.attent)
        cls.screenshot_util = ScreenshotUtils(cls.driver)
        cls.report_file_txt = os.path.join(os.getcwd(), f"test_report.txt")
        cls.report_file_html = os.path.join(os.getcwd(), f"test_report.html")



    def run_section(self, section_name, func):
        try:
            func()
            self.results.append((section_name, "SUCCESS", "", None))
            print(f"[{section_name}] SUCCESS")
        except Exception as e:
            self.no_data.check_and_handle_popup()
            self.no_data.handle_error_popup()
            screenshot_name = f"{section_name}_error"
            screenshot_path = self.screenshot_util.take_screenshot(screenshot_name)
            self.results.append((section_name, "FAILED", str(e), screenshot_path))
            print(f"[{section_name}] FAILED: {e}")

    def test_login_valid(self):
        driver = self.driver
        driver.get("http://172.25.2.63:8079")

        #Login
        Log = Login(driver)
        Log.enter_employeeID_fields("admin01")
        #Log.enter_exercise("2025")
        Log.enter_password("admin0100")
        Log.click_connection_button()

        home = homePage(driver)
        home.click_my_operations()
        
        # def Profile():
        #     home.click_profile()
        #     profile = img_view_profile_page(driver)
        #     profile.click_Informatios_Personelles()
        #     profile.click_Informatios_Professionelles()
        #     profile.click_Contract()
        #     profile.click_curriculum_Vitae()
        #     profile.click_Managers()
        #     profile.click_Historique()
        #     profile.click_Evaluation()
        #     profile.click_Compte_Employe()

        def Objectives():
            home.click_objectives()


        def Achievement():
            home.click_achievement()

        def Realization_Report():
            home.click_realisation_Reports()

        def Absences():
            home.click_leave_or_absence_req()

        def TrainingRequest():
            home.click_training_req()

        def Mes_sessionsFormation():
            home.click_Mes_Session_Formation()


        def List_DemandeFormation():
            home.click_Liste_de_Demande_Formation()

        def Disciplinary_Note():
            home.click_disciplinary_note()
    
        def Sanction():
            home.click_sanction()

        def ReturnAbsences(): 
            home.click_RETURN_ABSENCE()

        def MissionRequest():
            home.click_Mission_req()

        def ReturnMission():
            home.click_return_mission()

        def LoanApplication():
            home.click_loadn_application()


        def Bulletin():
            home.click_bulletins()


        def MedicalSummonses():
            home.click_Medical_summonses()

        
        # self.run_section("Profile", Profile)
        self.run_section("Objectives", Objectives)
        self.run_section("Achievement", Achievement)
        self.run_section("Realization_Report", Realization_Report)
        self.run_section("Absences", Absences)
        self.run_section("TrainingRequest", TrainingRequest)
        self.run_section("Mes_sessionsFormation", Mes_sessionsFormation)
        self.run_section("List_DemandeFormation", List_DemandeFormation)
        self.run_section("Disciplinary_Note", Disciplinary_Note)
        self.run_section("Sanction", Sanction)
        self.run_section("ReturnAbsences", ReturnAbsences)
        self.run_section("MissionRequest", MissionRequest)
        self.run_section("ReturnMission", ReturnMission)
        self.run_section("LoanApplication", LoanApplication)
        self.run_section("Bulletin", Bulletin)
        self.run_section("MedicalSummonses", MedicalSummonses)
        
    @classmethod
    def tearDownClass(cls):
        if hasattr(cls, 'driver') and cls.driver:
            cls.driver.quit()

        # ---------- TEXT REPORT ----------
        with open(cls.report_file_txt, "a", encoding="utf-8") as f:
            f.write("=== Test Execution Report ===\n")
            f.write(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            for section, status, error, _ in cls.results:
                f.write(f"Section: {section}\n")
                f.write(f"Status : {status}\n")
                if status == "FAILED":
                    f.write(f"Error  : {error}\n")
                f.write("-" * 40 + "\n")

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

        print(f"\nReports saved to:\n- {cls.report_file_txt}\n- {cls.report_file_html}")


if __name__ == "__main__":
    unittest.main()
