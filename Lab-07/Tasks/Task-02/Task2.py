from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://demoqa.com/automation-practice-form")

phone_field = driver.find_element(By.ID, "userNumber")
submit_btn = driver.find_element(By.ID, "submit")

phone_field.send_keys("abcdefghij")
driver.execute_script("arguments[0].scrollIntoView(true);", submit_btn)
driver.execute_script("arguments[0].click();", submit_btn)
time.sleep(1)

print("Value in phone field:", phone_field.get_attribute("value"))
print("Border color (should be red):", phone_field.value_of_css_property("border-color"))
print("Validation message:", phone_field.get_attribute("validationMessage"))

phone_field.clear()
phone_field.send_keys("0300123456")
print("Valid number entered:", phone_field.get_attribute("value"))
print("Border color (valid):", phone_field.value_of_css_property("border-color"))

driver.quit()