# Task 1: handle all three alert types (simple, confirm, prompt) in one script.
# (Also covers Task 2 - confirm result text, and Task 3 - prompt verification.)
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)

try:
    driver.maximize_window()
    driver.get("https://demoqa.com/alerts")

    # --- Task 1(a): Simple Alert ---
    alert_btn = driver.find_element(By.ID, "alertButton")
    driver.execute_script("arguments[0].scrollIntoView(true);", alert_btn)
    alert_btn.click()
    wait.until(EC.alert_is_present())
    simple_alert = driver.switch_to.alert
    print("1. Simple Alert Text:", simple_alert.text)
    simple_alert.accept()

    # --- Task 1(b) & Task 2: Confirm Dialog (Dismiss & Capture Result) ---
    confirm_btn = driver.find_element(By.ID, "confirmButton")
    driver.execute_script("arguments[0].scrollIntoView(true);", confirm_btn)
    confirm_btn.click()
    wait.until(EC.alert_is_present())
    confirm_alert = driver.switch_to.alert
    print("2. Confirm Dialog Text:", confirm_alert.text)
    confirm_alert.dismiss()

    confirm_result = driver.find_element(By.ID, "confirmResult").text
    print("   Confirm Page Result:", confirm_result)
    assert confirm_result == "You selected Cancel"

    # --- Task 1(c) & Task 3: Prompt Dialog (Enter Name & Verify Response) ---
    prompt_btn = driver.find_element(By.ID, "promtButton")
    driver.execute_script("arguments[0].scrollIntoView(true);", prompt_btn)
    prompt_btn.click()
    wait.until(EC.alert_is_present())
    prompt_alert = driver.switch_to.alert
    print("3. Prompt Dialog Text:", prompt_alert.text)

    student_name = "Ubaid Abid"
    prompt_alert.send_keys(student_name)
    prompt_alert.accept()

    prompt_result = driver.find_element(By.ID, "promptResult").text
    print("   Prompt Page Response:", prompt_result)
    assert student_name in prompt_result, "Student name not found in prompt response!"
    print("Verification Successful: Name appears in the prompt response.")

finally:
    driver.quit()
