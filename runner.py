# runner.py
import os
import base64
import datetime
import traceback
from io import BytesIO
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import TimeoutException, NoSuchElementException, WebDriverException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

def _save_and_b64(driver, prefix="failure"):
    png = driver.get_screenshot_as_png()
    ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    os.makedirs("screenshots", exist_ok=True)
    fname = f"screenshots/{prefix}_{ts}.png"
    with open(fname, "wb") as f:
        f.write(png)
    b64 = base64.b64encode(png).decode("utf-8")
    return fname, b64

def run_order_test(server_url: str, headless: bool = True, timeout: int = 30) -> dict:
    """
    server_url example: http://127.0.0.1:5000
    Returns a dict: {'status': 'pass'} OR {'status':'fail', 'error': '...', 'screenshot': '<base64>', 'file': 'screenshots/...png'}
    """
    options = Options()
    # Headless settings (CI friendly)
    if headless:
        # use new headless where available
        try:
            options.add_argument("--headless=new")
        except Exception:
            options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--window-size=1200,800")
    # Create driver via webdriver-manager (auto-downloads matching chromedriver)
    service = Service(ChromeDriverManager().install())
    driver = None
    try:
        driver = webdriver.Chrome(service=service, options=options)
        driver.set_page_load_timeout(timeout)
        # 1) open homepage (order form)
        driver.get(server_url + "/")
        wait = WebDriverWait(driver, 15)

        # 2) Fill the form (ids/names used in templates)
        # Wait for form fields to exist
        wait.until(EC.presence_of_element_located((By.NAME, "name")))
        driver.find_element(By.NAME, "name").clear()
        driver.find_element(By.NAME, "name").send_keys("Automated Tester")
        driver.find_element(By.NAME, "email").clear()
        driver.find_element(By.NAME, "email").send_keys("test@example.com")
        driver.find_element(By.NAME, "product").clear()
        driver.find_element(By.NAME, "product").send_keys("Widget Pro")
        driver.find_element(By.NAME, "quantity").clear()
        driver.find_element(By.NAME, "quantity").send_keys("2")
        driver.find_element(By.NAME, "address").clear()
        driver.find_element(By.NAME, "address").send_keys("101 Test Lane, CI City")

        # 3) Submit
        driver.find_element(By.ID, "place-order-btn").click()

        # 4) Wait for success message on the success page
        wait.until(EC.presence_of_element_located((By.ID, "success-message")))
        msg = driver.find_element(By.ID, "success-message").text
        if "Order placed successfully" in msg or "Order placed" in msg:
            return {"status": "pass", "message": msg}
        else:
            # unexpected content
            fname, b64 = _save_and_b64(driver)
            return {"status": "fail", "error": f"Unexpected success message: {msg}", "screenshot": b64, "file": fname}
    except Exception as e:
        # On any failure capture screenshot and return details
        try:
            if driver:
                fname, b64 = _save_and_b64(driver)
            else:
                fname, b64 = None, None
        except Exception:
            fname, b64 = None, None
        tb = traceback.format_exc()
        return {"status": "fail", "error": str(e), "traceback": tb, "screenshot": b64, "file": fname}
    finally:
        if driver:
            driver.quit()
