import os
from datetime import datetime


class ScreenshotUtils:
    def __init__(self, driver, screenshot_dir=r'C:\\Users\\delph\\Desktop\Project de stage\\Screenshots'):
        self.driver = driver
        self.screenshot_dir = screenshot_dir
        os.makedirs(screenshot_dir, exist_ok=True)

    def take_screenshot(self, name):
        timestamp = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
        filename = f"{name}_{timestamp}.png"
        filepath = os.path.join(self.screenshot_dir, filename)
        self.driver.save_screenshot(filepath)
        print(f"[Screenshot Saved] {filepath}")
        return filepath