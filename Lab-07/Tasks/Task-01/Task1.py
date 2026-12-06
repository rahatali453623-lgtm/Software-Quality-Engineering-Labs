from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://demoqa.com/automation-practice-form")

submit_btn = driver.find_element(By.ID, "submit")
driver.execute_script("arguments[0].scrollIntoView(true);", submit_btn)
driver.execute_script("arguments[0].click();", submit_btn)
time.sleep(1)

first_name = driver.find_element(By.ID, "firstName")
last_name = driver.find_element(By.ID, "lastName")
mobile = driver.find_element(By.ID, "userNumber")

print("First Name border color:", first_name.value_of_css_property("border-color"))
print("Last Name border color:", last_name.value_of_css_property("border-color"))
print("Mobile border color:", mobile.value_of_css_property("border-color"))

print("First Name message:", first_name.get_attribute("validationMessage"))
print("Last Name message:", last_name.get_attribute("validationMessage"))
print("Mobile message:", mobile.get_attribute("validationMessage"))
driver.quit()
