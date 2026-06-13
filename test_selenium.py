from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import time

# ── Anti-bot Chrome Options ──────────────────────────────────────
options = Options()
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_experimental_option("excludeSwitches", ["enable-automation"])
options.add_experimental_option("useAutomationExtension", False)
options.add_argument("--start-maximized")
options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")

# ── Setup Driver ─────────────────────────────────────────────────
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service, options=options)

# Hide webdriver property from JavaScript
driver.execute_cdp_cmd("Page.addScriptToEvaluateOnNewDocument", {
    "source": "Object.defineProperty(navigator, 'webdriver', {get: () => undefined})"
})

wait = WebDriverWait(driver, 10)

try:
    # ── STEP 1: Go to Google and Search ─────────────────────────
    print("Step 1: Opening Google...")
    driver.get("https://www.google.com")
    time.sleep(3)

    search_box = wait.until(EC.presence_of_element_located((By.NAME, "q")))
    search_box.clear()
    search_box.send_keys("automation for beginners")
    time.sleep(1)
    search_box.send_keys(Keys.RETURN)
    print("✅ Searched for 'automation for beginners'")
    time.sleep(3)

    # ── STEP 2: Click first search result ───────────────────────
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

    # ── STEP 4: Open new tab and search Facebook ─────────────────
    print("Step 4: Opening new tab...")
    driver.execute_script("window.open('');")
    driver.switch_to.window(driver.window_handles[1])
    driver.get("https://www.google.com")
    time.sleep(2)

    search_box2 = wait.until(EC.presence_of_element_located((By.NAME, "q")))
    search_box2.clear()
    search_box2.send_keys("Facebook sign in")
    time.sleep(1)
    search_box2.send_keys(Keys.RETURN)
    print("✅ Searched 'Facebook sign in' in new tab")
    time.sleep(2)

    # ── STEP 5: Switch back to first tab ────────────────────────
    print("Step 5: Switching back to first tab...")
    driver.switch_to.window(driver.window_handles[0])
    print("✅ Switched back to previous tab")
    time.sleep(2)

    print("\n🎉 All steps completed successfully!")

finally:
    time.sleep(3)
    driver.quit()
    print("Browser closed.")