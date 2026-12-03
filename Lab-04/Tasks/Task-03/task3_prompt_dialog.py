# Task 3: handle a prompt dialog by entering a name and verifying the response text.
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/alerts")

    btn = driver.find_element(By.ID, "promtButton")
    driver.execute_script("arguments[0].scrollIntoView(true);", btn)
    btn.click()

    WebDriverWait(driver, 10).until(EC.alert_is_present())
    prompt = driver.switch_to.alert
    print("Prompt message:", prompt.text)
    prompt.send_keys("Ubaid Abid")
    prompt.accept()

    result = driver.find_element(By.ID, "promptResult")
    print("Prompt response:", result.text)
    assert "Ubaid Abid" in result.text
finally:
    driver.quit()
