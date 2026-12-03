from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get('https://www.wikipedia.org/')

# Locate all anchor tags using By.TAG_NAME
links = driver.find_elements(By.TAG_NAME, 'a')

# Print the total number of links found
print(f"Total links found: {len(links)}")

driver.quit()
