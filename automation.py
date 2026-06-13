from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import time

# ── Setup Chrome Driver ──────────────────────────────────────────
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)
driver.maximize_window()
wait = WebDriverWait(driver, 10)

try:
    # ── STEP 1: Go to Google and search ─────────────────────────
    print("Step 1: Opening Google...")
    driver.get("https://www.google.com")
    time.sleep(2)

    search_box = wait.until(EC.presence_of_element_located((By.NAME, "q")))
    search_box.clear()
    search_box.send_keys("automation for beginners")
    search_box.send_keys(Keys.RETURN)
    print("✅ Searched for 'automation for beginners'")
    time.sleep(2)

    # ── STEP 2: Click first search result (navigate to other page) ─
    print("Step 2: Clicking first result...")
    first_result = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "h3")))
    first_result.click()
    print("✅ Navigated to first result page")
    time.sleep(3)

    # ── STEP 3: Refresh the page ─────────────────────────────────
    print("Step 3: Refreshing the page...")
    driver.refresh()
    print("✅ Page refreshed")
    time.sleep(2)

    # ── STEP 4: Open a new tab and search for Facebook ───────────
    print("Step 4: Opening new tab...")
    driver.execute_script("window.open('');")          # open blank tab
    driver.switch_to.window(driver.window_handles[1])  # switch to new tab
    driver.get("https://www.google.com")
    time.sleep(2)

    search_box2 = wait.until(EC.presence_of_element_located((By.NAME, "q")))
    search_box2.clear()
    search_box2.send_keys("Facebook sign in")
    search_box2.send_keys(Keys.RETURN)
    print("✅ Searched for 'Facebook sign in' in new tab")
    time.sleep(2)

    # ── STEP 5: Switch back to the previous (first) tab ──────────
    print("Step 5: Switching back to first tab...")
    driver.switch_to.window(driver.window_handles[0])
    print("✅ Switched back to previous tab")
    time.sleep(2)

    print("\n🎉 All steps completed successfully!")

finally:
    time.sleep(3)
    driver.quit()
    print("Browser closed.")