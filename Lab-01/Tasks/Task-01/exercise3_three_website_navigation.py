from selenium import webdriver

driver = webdriver.Chrome()

websites = [
    "https://www.google.com",
    "https://www.wikipedia.org",
    "https://www.github.com"
]

for website in websites:
    driver.get(website)
    print("Title:", driver.title)
    print("URL:", driver.current_url)
    print()

driver.back()
driver.back()

print("After going back twice:")
print("Title:", driver.title)

driver.forward()

print("After going forward once:")
print("Title:", driver.title)

driver.quit()
