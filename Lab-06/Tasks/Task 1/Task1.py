from selenium import webdriver
import time
driver = webdriver.Chrome()
driver.maximize_window()
# Website 1
driver.get("https://www.wikipedia.org")
time.sleep(2)
driver.save_screenshot("wikipedia_screenshot.png")
print("Screenshot 1 saved.")
# Website 2
driver.get("https://www.python.org")
time.sleep(2)
driver.save_screenshot("python_screenshot.png")
print("Screenshot 2 saved.")
# Website 3
driver.get("https://www.github.com")
time.sleep(2)
driver.save_screenshot("github_screenshot.png")
print("Screenshot 3 saved.")
driver.quit()