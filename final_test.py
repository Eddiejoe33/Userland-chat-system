from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
import os

print("FINAL TEST - Trying to make it work...")

# Test path 1: Try with chromium-browser
print("\n1. Testing with /usr/bin/chromium-browser...")
try:
    options = Options()
    options.binary_location = '/usr/bin/chromium-browser'
    options.add_argument('--headless')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    
    driver = webdriver.Chrome(options=options)
    driver.get("https://example.com")
    print(f"   ✓ SUCCESS! Title: {driver.title}")
    driver.quit()
except Exception as e:
    print(f"   ✗ Failed: {str(e)[:100]}")

# Test path 2: Try with ChromeDriver only
print("\n2. Testing with ChromeDriver only...")
try:
    options = Options()
    options.add_argument('--headless')
    options.add_argument('--no-sandbox')
    
    service = Service('/usr/local/bin/chromedriver')
    driver = webdriver.Chrome(service=service, options=options)
    driver.get("https://example.com")
    print(f"   ✓ SUCCESS! Title: {driver.title}")
    driver.quit()
except Exception as e:
    print(f"   ✗ Failed: {str(e)[:100]}")

# Test path 3: Try Firefox
print("\n3. Testing Firefox...")
try:
    from selenium.webdriver.firefox.options import Options as FirefoxOptions
    from selenium.webdriver.firefox.service import Service as FirefoxService
    
    options = FirefoxOptions()
    options.headless = True
    
    service = FirefoxService('/usr/local/bin/geckodriver')
    driver = webdriver.Firefox(service=service, options=options)
    driver.get("https://example.com")
    print(f"   ✓ SUCCESS! Title: {driver.title}")
    driver.quit()
except Exception as e:
    print(f"   ✗ Failed: {str(e)[:100]}")

# Test path 4: Try undetected-chromedriver
print("\n4. Testing undetected-chromedriver...")
try:
    import undetected_chromedriver as uc
    driver = uc.Chrome(headless=True)
    driver.get("https://example.com")
    print(f"   ✓ SUCCESS! Title: {driver.title}")
    driver.quit()
except Exception as e:
    print(f"   ✗ Failed: {str(e)[:100]}")

print("\n" + "="*50)
print("SUMMARY: All tests completed.")
print("If any test succeeded, you can use that method!")
