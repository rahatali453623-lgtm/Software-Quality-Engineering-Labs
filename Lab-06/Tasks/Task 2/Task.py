from selenium import webdriver
from selenium.webdriver.common.by import By
import time
driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://www.python.org")
time.sleep(2)
# Locate the header element
header = driver.find_element(By.TAG_NAME, "header")
# Capture only the header
header.screenshot("header_screenshot.png")
print("Header screenshot saved.")
driver.quit()