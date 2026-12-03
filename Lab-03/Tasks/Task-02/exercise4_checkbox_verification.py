from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# 1. Launch browser and navigate to DemoQA Practice Form
driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://demoqa.com/automation-practice-form")
time.sleep(2)

# 2. Locate the 'Sports' hobby checkbox input and its clickable label
sports_checkbox = driver.find_element(By.ID, "hobbies-checkbox-1")
sports_label = driver.find_element(By.CSS_SELECTOR, "label[for='hobbies-checkbox-1']")
driver.execute_script("arguments[0].scrollIntoView(true);", sports_label)

# 3. Record initial state without assuming it
initial_state = sports_checkbox.is_selected()
print("Initial checkbox state:", initial_state)

# 4. First click: toggle state and verify the new state
sports_label.click()
time.sleep(1)
after_first_click = sports_checkbox.is_selected()
print("State after 1st click :", after_first_click)
assert after_first_click != initial_state, "Checkbox state did not change on first click!"

# 5. Second click: toggle again and verify it returns to original state
sports_label.click()
time.sleep(1)
after_second_click = sports_checkbox.is_selected()
print("State after 2nd click :", after_second_click)
assert after_second_click == initial_state, "Checkbox did not return to its original state!"

print("Verification Passed: Checkbox toggled and returned to original state.")

# 6. Close the browser
driver.quit()
