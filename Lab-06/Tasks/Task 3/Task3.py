import unittest
from datetime import datetime
from selenium import webdriver
class ScreenshotTest(unittest.TestCase):
    def setUp(self):
        self.driver = webdriver.Chrome()
    def take_screenshot(self, name):
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = "failure_" + name + "_" + timestamp + ".png"
        self.driver.save_screenshot(filename)
        print("Screenshot saved:", filename)
    def test_page_title(self):
        try:
            self.driver.get("https://www.google.com")
            assert "Google" in self.driver.title
        except AssertionError:
            self.take_screenshot("test_page_title")
            raise
    def test_wikipedia_title(self):
        try:
            self.driver.get("https://www.wikipedia.org")
            assert "Wikipedia" in self.driver.title
        except AssertionError:
            self.take_screenshot("test_wikipedia_title")
            raise
    def test_wrong_title(self):
        try:
            self.driver.get("https://www.python.org")
            assert "Facebook" in self.driver.title
        except AssertionError:
            self.take_screenshot("test_wrong_title")
            raise
    def tearDown(self):
        self.driver.quit()
if __name__ == "__main__":
    unittest.main()