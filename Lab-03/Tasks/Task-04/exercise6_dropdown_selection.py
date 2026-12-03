from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

# 1. Launch browser and navigate to a page with a standard HTML <select> element
driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://demoqa.com/select-menu")
time.sleep(2)

# 2. Locate the Old Style Select Menu (<select id="oldSelectMenu">) and wrap in Select
dropdown_element = driver.find_element(By.ID, "oldSelectMenu")
select = Select(dropdown_element)

# 3. Select option by visible text
select.select_by_visible_text("Blue")
time.sleep(1)
print("Selected by visible text ('Blue') :", select.first_selected_option.text)
assert select.first_selected_option.text == "Blue"

# 4. Select option by index (index 2 corresponds to 'Green')
select.select_by_index(2)
time.sleep(1)
print("Selected by index (2) :", select.first_selected_option.text)
assert select.first_selected_option.text == "Green"

# 5. Select option by value attribute (value='4' corresponds to 'Purple')
select.select_by_value("4")
time.sleep(1)
print("Selected by value ('4') :", select.first_selected_option.text)
assert select.first_selected_option.text == "Purple"

# 6. Close the browser
driver.quit()
