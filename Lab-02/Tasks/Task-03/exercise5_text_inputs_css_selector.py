from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get('https://www.w3schools.com/html/html_forms.asp')

text_inputs = driver.find_elements(By.CSS_SELECTOR, "input[type='text']")

print(f"Total text inputs found: {len(text_inputs)}")

for elem in text_inputs:
    print(f"Input identifying attribute (id): {elem.get_attribute('id')}")

driver.quit()
