# Task 2: dismiss a confirm dialog, then capture and print the result text on the page.
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/alerts")

    btn = driver.find_element(By.ID, "confirmButton")
    driver.execute_script("arguments[0].scrollIntoView(true);", btn)
    btn.click()

    WebDriverWait(driver, 10).until(EC.alert_is_present())
    confirm = driver.switch_to.alert
    print("Confirm text:", confirm.text)
    confirm.dismiss()  # Click Cancel

    result = driver.find_element(By.ID, "confirmResult")
    print("Page result:", result.text)
finally:
    driver.quit()
