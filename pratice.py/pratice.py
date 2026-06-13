from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

# Selenium Manager auto-handles ChromeDriver
driver = webdriver.Chrome()

driver.get("https://www.google.com")
driver._check_if_webdriver_is_alive
driver.find_element(By.NAME, "q").send_keys("Selenium Python automation")
driver.implicitly_wait(10)  # Wait for elements to load
print("Title:", driver.title)  # Should print: Title: Google



