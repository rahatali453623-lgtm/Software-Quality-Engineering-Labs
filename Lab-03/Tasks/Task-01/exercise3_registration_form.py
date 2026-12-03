from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# 1. Launch the browser and navigate to DemoQA Practice Form
driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://demoqa.com/automation-practice-form")
time.sleep(2)

# 2. Locate text input fields and enter registration details
first_name = driver.find_element(By.ID, "firstName")
last_name = driver.find_element(By.ID, "lastName")
email = driver.find_element(By.ID, "userEmail")
mobile = driver.find_element(By.ID, "userNumber")

first_name.clear()
first_name.send_keys("Ubaid")
last_name.clear()
last_name.send_keys("Abid")
email.clear()
email.send_keys("ubaid.abid@example.com")

# 3. Select a gender option (clicking associated label to avoid input interception)
male_radio = driver.find_element(By.ID, "gender-radio-1")
male_label = driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-1']")
driver.execute_script("arguments[0].scrollIntoView(true);", male_label)
male_label.click()

# 4. Enter mobile number
mobile.clear()
mobile.send_keys("0300123456")
time.sleep(1)

# 5. Verify the entered values and selected state before closing
assert first_name.get_attribute("value") == "Ubaid", "First name mismatch!"
assert last_name.get_attribute("value") == "Abid", "Last name mismatch!"
assert email.get_attribute("value") == "ubaid.abid@example.com", "Email mismatch!"
assert male_radio.is_selected() is True, "Male radio option was not selected!"
assert mobile.get_attribute("value") == "0300123456", "Mobile number mismatch!"

print("--- Exercise 3: Verification Results ---")
print("First Name :", first_name.get_attribute("value"))
print("Last Name :", last_name.get_attribute("value"))
print("Email :", email.get_attribute("value"))
print("Gender Male:", male_radio.is_selected())
print("Mobile :", mobile.get_attribute("value"))

# 6. Close the browser
driver.quit()
