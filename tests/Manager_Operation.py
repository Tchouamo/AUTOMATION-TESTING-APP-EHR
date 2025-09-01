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


class ManagementOperationTest(unittest.TestCase):

    results = []
    @classmethod
    def setUpClass(cls):
        cls.driver = webdriver.Chrome()
        cls.driver.maximize_window()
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

        def Manager_Valide_document():
            home.click_Manager_Valide_document()

        def Global_Status_Objectives():
            home.click_global_status_objectives()

        def Global_state_Completion():
            home.click_global_state_Completion()

        def Manager_realization():
            home.click_Manager_realization()

        def Manager_Disciplinary_note():
            home.click_Manager_disciplinary_note()

        def Manager_Sanction():
            home.click_Manager_sanction()

        def Manager_Effective_return():
            home.click_Manager_effective_return()

        self.run_section("Manager_Valide_document", Manager_Valide_document)
        self.run_section("Global_Status_Objectives", Global_Status_Objectives)
        self.run_section("Global_state_Completion", Global_state_Completion)
        self.run_section(" Manager_realization", Manager_realization)
        self.run_section("Manager_Disciplinary_note", Manager_Disciplinary_note)
        self.run_section("Manager_Sanction", Manager_Sanction)
        self.run_section("Manager_Effective_return", Manager_Effective_return)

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
        with open(cls.report_file_html, "a", encoding="utf-8") as f:  # "w" so it overwrites, not appends
            f.write("<html><head><title>Test Report</title>")
            f.write("""
            <style>
            body { font-family: Arial, sans-serif; background: #f7f7f7; padding: 20px; }
            .success { color: green; font-weight: bold; }
            .failed { color: red; font-weight: bold; }
            .section { background: white; padding: 15px; margin-bottom: 10px; border-radius: 5px; box-shadow: 0 0 5px #ccc; }
            img { max-width: 600px; border: 1px solid #ccc; border-radius: 5px; margin-top: 10px; }
            </style>
            """)
            f.write("</head><body>")
            f.write(f"<h1>Test Execution Report</h1>")
            f.write(f"<p>Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>")

            for section, status, error, screenshot_path in cls.results:
                css_class = "success" if status == "SUCCESS" else "failed"
                f.write(f"<div class='section'>")
                f.write(f"<h2>{section}</h2>")
                f.write(f"<p class='{css_class}'>Status: {status}</p>")
                if status == "FAILED":
                    f.write(f"<p><b>Error:</b> {error}</p>")
                    if screenshot_path:
                        f.write(f"<p><img src='{screenshot_path}' alt='Screenshot'></p>")
                f.write("</div>")

            f.write("</body></html>")

        print(f"\nReports saved to:\n- {cls.report_file_txt}\n- {cls.report_file_html}")


if __name__ == "__main__":
    unittest.main()
