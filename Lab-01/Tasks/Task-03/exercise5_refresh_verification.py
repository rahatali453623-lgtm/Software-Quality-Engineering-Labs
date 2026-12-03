from selenium import webdriver

driver = webdriver.Chrome()

driver.get("https://www.google.com")

title_before = driver.title

driver.refresh()

title_after = driver.title

print("Title before refresh:", title_before)
print("Title after refresh:", title_after)

if title_before == title_after:
    print("Title remained the same before and after refresh.")
else:
    print("Title changed after refresh.")

driver.quit()
