from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get('https://practicetestautomation.com/practice-test-login/')

elem1 = driver.find_element(By.ID, 'username')
print("ID successfully located.")

elem2 = driver.find_element(By.NAME, 'username')
print("NAME successfully located.")

elem3 = driver.find_element(By.XPATH, '//input[@name="username"]')
print("XPATH successfully located.")

driver.quit()
