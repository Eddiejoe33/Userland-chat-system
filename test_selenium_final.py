from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import time
import os

print("=" * 60)
print("Testing Selenium Browser Connection")
print("=" * 60)

# Method 1: Using webdriver-manager (automatic driver management)
try:
    print("\n1. Testing with webdriver-manager...")
    service = Service(ChromeDriverManager().install())
    options = Options()
    
    # For ARM/headless environments
    options.add_argument('--headless')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    options.add_argument('--disable-gpu')
    
    driver = webdriver.Chrome(service=service, options=options)
    driver.get("https://www.google.com")
    print(f"   ✓ Connected! Page title: {driver.title}")
    driver.quit()
    print("   ✓ Success with webdriver-manager")
except Exception as e1:
    print(f"   ✗ Method 1 failed: {str(e1)[:100]}")

# Method 2: Using system chromium-browser
try:
    print("\n2. Testing with system chromium-browser...")
    options = Options()
    options.binary_location = '/usr/bin/chromium-browser'
    options.add_argument('--headless')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    
    # Try different driver paths
    driver_paths = [
        '/usr/bin/chromedriver',
        '/usr/lib/chromium-browser/chromedriver',
        '/usr/local/bin/chromedriver'
    ]
    
    for driver_path in driver_paths:
        if os.path.exists(driver_path):
            print(f"   Found chromedriver at: {driver_path}")
            service = Service(driver_path)
            driver = webdriver.Chrome(service=service, options=options)
            driver.get("https://httpbin.org/html")
            print(f"   ✓ Connected! Page: {driver.title}")
            driver.quit()
            print("   ✓ Success with system chromium")
            break
    else:
        print("   No chromedriver found in common locations")
except Exception as e2:
    print(f"   ✗ Method 2 failed: {str(e2)[:100]}")

# Method 3: Using Firefox (alternative)
try:
    print("\n3. Testing Firefox as alternative...")
    from selenium.webdriver.firefox.service import Service as FirefoxService
    from webdriver_manager.firefox import GeckoDriverManager
    
    service = FirefoxService(GeckoDriverManager().install())
    options = webdriver.FirefoxOptions()
    options.add_argument('--headless')
    
    driver = webdriver.Firefox(service=service, options=options)
    driver.get("https://httpbin.org/html")
    print(f"   ✓ Firefox connected! Page: {driver.title}")
    driver.quit()
    print("   ✓ Success with Firefox")
except Exception as e3:
    print(f"   ✗ Method 3 failed: {str(e3)[:100]}")

print("\n" + "=" * 60)
print("Troubleshooting tips:")
print("1. Ensure chromium-browser is installed: sudo apt install chromium-browser")
print("2. Check chromedriver: ls -la /usr/bin/chromedriver")
print("3. Try Firefox: sudo apt install firefox-esr")
print("=" * 60)
