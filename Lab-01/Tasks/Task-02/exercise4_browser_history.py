from selenium import webdriver

driver = webdriver.Chrome()

driver.get("https://www.google.com")
driver.get("https://www.wikipedia.org")
driver.get("https://www.github.com")

driver.back()
driver.back()

print("After going back twice:")
print("Title:", driver.title)

driver.forward()

print("After going forward once:")
print("Title:", driver.title)

driver.quit()
