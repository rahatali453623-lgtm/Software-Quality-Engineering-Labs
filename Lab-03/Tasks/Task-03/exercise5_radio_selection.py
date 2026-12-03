from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# 1. Launch browser and navigate to DemoQA Practice Form
driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://demoqa.com/automation-practice-form")
time.sleep(2)

# 2. Locate all three gender radio inputs and their clickable labels
male_radio = driver.find_element(By.ID, "gender-radio-1")
female_radio = driver.find_element(By.ID, "gender-radio-2")
other_radio = driver.find_element(By.ID, "gender-radio-3")

male_label = driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-1']")
female_label = driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-2']")
driver.execute_script("arguments[0].scrollIntoView(true);", male_label)

# 3. Select the first option ('Male') and verify states
male_label.click()
time.sleep(1)
print("After selecting Male -> Male:", male_radio.is_selected(),
      "| Female:", female_radio.is_selected(),
      "| Other:", other_radio.is_selected())
assert (male_radio.is_selected() and not female_radio.is_selected()
        and not other_radio.is_selected())

# 4. Select another option ('Female') in the same radio group and verify mutual exclusivity
female_label.click()
time.sleep(1)
print("After selecting Female -> Male:", male_radio.is_selected(),
      "| Female:", female_radio.is_selected(),
      "| Other:", other_radio.is_selected())
assert (female_radio.is_selected() and not male_radio.is_selected()
        and not other_radio.is_selected())

print("Verification Passed: Only one radio option remains selected in the group.")

# 5. Close the browser
driver.quit()
