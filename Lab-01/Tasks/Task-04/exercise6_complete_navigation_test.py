from selenium import webdriver

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://www.google.com")

print("First website:")
print("Title:", driver.title)
print("URL:", driver.current_url)

driver.get("https://www.wikipedia.org")

print("\nSecond website:")
print("Title:", driver.title)
print("URL:", driver.current_url)

driver.back()

print("\nAfter going back:")
print("Title:", driver.title)

driver.forward()

print("\nAfter going forward:")
print("Title:", driver.title)

driver.refresh()

print("\nAfter refresh:")
print("Title:", driver.title)

driver.quit()
