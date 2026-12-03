from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get('https://www.w3schools.com/html/html_tables.asp')

# 2nd <td> inside the 3rd <tr> of the table with id="customers"
xpath_expr = '//table[@id="customers"]//tr[3]/td[2]'
cell = driver.find_element(By.XPATH, xpath_expr)

print(f"Cell text is: {cell.text}")

driver.quit()
