from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()

try:
    driver.implicitly_wait(10)
    driver.get("https://demoqa.com/dynamic-properties")

    # Implicit wait timing
    start = time.time()
    element1 = driver.find_element(By.ID, "enableAfter")
    implicit_time = time.time() - start

    print("Implicit Wait:")
    print("Element located:", element1.text)
    print("Time taken:", round(implicit_time, 2), "seconds")

    # Explicit wait timing
    start = time.time()
    element2 = WebDriverWait(driver, 15).until(
        EC.element_to_be_clickable((By.ID, "colorChange"))
    )
    explicit_time = time.time() - start

    print("\nExplicit Wait:")
    print("Element located:", element2.text)
    print("Time taken:", round(explicit_time, 2), "seconds")

    print("\nComparison:")
    print("Implicit Wait:", round(implicit_time, 2), "seconds")
    print("Explicit Wait:", round(explicit_time, 2), "seconds")
finally:
    driver.quit()
