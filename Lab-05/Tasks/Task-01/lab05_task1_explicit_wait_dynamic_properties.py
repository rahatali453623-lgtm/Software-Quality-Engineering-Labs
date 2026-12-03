from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/dynamic-properties")

    wait = WebDriverWait(driver, 15)

    button1 = wait.until(
        EC.element_to_be_clickable((By.ID, "enableAfter"))
    )
    button1.click()
    print("Enable button clicked successfully")

    button2 = wait.until(
        EC.visibility_of_element_located((By.ID, "colorChange"))
    )
    print("Color change button is visible")

    button3 = wait.until(
        EC.visibility_of_element_located((By.ID, "visibleAfter"))
    )
    button3.click()
    print("Visible after button clicked successfully")
finally:
    driver.quit()
