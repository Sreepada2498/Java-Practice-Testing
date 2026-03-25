from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

driver.get("https://testautomationpractice.blogspot.com/")
driver.maximize_window()

wait = WebDriverWait(driver, 10)

name_field = wait.until(EC.visibility_of_element_located((By.ID, "name")))

name_field.click()   # ✅ fixed
name_field.send_keys("Sai Sreekar")

name_field = wait.until(EC.visibility_of_element_located((By.ID, "email")))

name_field.click()   # ✅ fixed
name_field.send_keys("tirumalasreekar2498@gmail.com")

name_field = wait.until(EC.visibility_of_element_located((By.ID, "phone")))

name_field.click()   # ✅ fixed
name_field.send_keys("9491036856")

name_field = wait.until(EC.visibility_of_element_located((By.ID, "textarea")))

name_field.click()   # ✅ fixed
name_field.send_keys("5-4-815/1, Vanasthalipuram")

name_field = wait.until(EC.visibility_of_element_located((By.ID, "male")))

name_field.click()   # ✅ fixed

driver.execute_script("window.scrollBy(600, 700);")

driver.find_element(By.ID, "thursday").click()

name_field = wait.until(EC.visibility_of_element_located((By.ID, "country")))

name_field.click()   # ✅ fixed
name_field.send_keys("India")

name_field.click() 

name_field = wait.until(EC.visibility_of_element_located((By.ID, "colors")))

name_field.click()   # ✅ fixed

name_field.send_keys("Green")

name_field = wait.until(EC.visibility_of_element_located((By.ID, "animals")))

name_field.click()   # ✅ fixed

name_field.send_keys("Cheetah")

date_input = driver.find_element(By.ID, "datepicker")

# Set value using JavaScript
driver.execute_script("arguments[0].value='03/25/2026';", date_input)

input("Press Enter to close...")



