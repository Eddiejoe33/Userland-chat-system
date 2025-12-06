from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import os
import sys

print("=" * 60)
print("Testing Chromium Selenium")
print("=" * 60)

# First, check what we have
print("\n1. System check:")
print(f"   Chromedriver exists: {os.path.exists('/usr/bin/chromedriver')}")
print(f"   Chromium exists: {os.path.exists('/usr/bin/chromium-browser')}")

if os.path.exists('/usr/bin/chromedriver'):
    print("   Checking chromedriver type...")
    with open('/usr/bin/chromedriver', 'rb') as f:
        first_bytes = f.read(4)
        if first_bytes == b'#!/b':  # It's a script
            print("   ⚠️ chromedriver is a script")
            # Read first line
            f.seek(0)
            first_line = f.readline().decode('utf-8', errors='ignore').strip()
            print(f"   First line: {first_line}")
        else:
            print("   ✓ chromedriver appears to be a binary")

# Try different approaches
print("\n2. Testing approaches:")

# Approach 1: Direct Chrome with minimal options
print("   Approach 1: Direct Chrome...")
try:
    options = Options()
    options.add_argument('--no-sandbox')  # Essential for Userland
    options.add_argument('--disable-dev-shm-usage')
    
    driver = webdriver.Chrome(options=options)
    driver.get("https://httpbin.org/html")
    print(f"     ✅ SUCCESS! Title: {driver.title}")
    driver.quit()
    print("\n🎉 CHROMIUM SELENIUM IS WORKING!")
    sys.exit(0)
except Exception as e:
    print(f"     ❌ Failed: {str(e)[:80]}")

# Approach 2: With service
print("\n   Approach 2: With service...")
try:
    options = Options()
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    
    service = Service('/usr/bin/chromedriver')
    driver = webdriver.Chrome(service=service, options=options)
    driver.get("https://httpbin.org/html")
    print(f"     ✅ SUCCESS! Title: {driver.title}")
    driver.quit()
    print("\n🎉 CHROMIUM SELENIUM IS WORKING!")
    sys.exit(0)
except Exception as e:
    print(f"     ❌ Failed: {str(e)[:80]}")

# Approach 3: Headless mode
print("\n   Approach 3: Headless mode...")
try:
    options = Options()
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    options.add_argument('--headless')
    
    driver = webdriver.Chrome(options=options)
    driver.get("https://httpbin.org/html")
    print(f"     ✅ SUCCESS! Title: {driver.title}")
    driver.quit()
    print("\n🎉 CHROMIUM SELENIUM IS WORKING!")
    sys.exit(0)
except Exception as e:
    print(f"     ❌ Failed: {str(e)[:80]}")

print("\n" + "=" * 60)
print("ALL APPROACHES FAILED")
print("\nRecommended next steps:")
print("1. Check chromedriver: cat /usr/bin/chromedriver")
print("2. Use undetected-chromedriver: pip install undetected-chromedriver")
print("3. Use MechanicalSoup (no browser): pip install mechanicalsoup")
print("=" * 60)
