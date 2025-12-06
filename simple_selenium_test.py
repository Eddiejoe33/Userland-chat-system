from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import time
import os

print("Simple Selenium Test")
print("=" * 50)

# Check if chromedriver exists
chromedriver_path = '/usr/bin/chromedriver'
if os.path.exists(chromedriver_path):
    print(f"✓ Found chromedriver at: {chromedriver_path}")
else:
    print(f"✗ chromedriver not found at {chromedriver_path}")
    print("Trying to find it...")
    result = os.popen('find /usr -name "*chromedriver*" 2>/dev/null').read()
    if result:
        print("Found chromedriver in:")
        print(result)
    else:
        print("No chromedriver found. Try: sudo apt install chromium-chromedriver")

# Setup browser options
options = Options()
options.add_argument('--headless')
options.add_argument('--no-sandbox')
options.add_argument('--disable-dev-shm-usage')

try:
    # Try using system chromedriver
    service = Service(chromedriver_path)
    driver = webdriver.Chrome(service=service, options=options)
    
    # Test connection
    driver.get("https://httpbin.org/html")
    print(f"\n✅ SUCCESS! Connected to: {driver.title}")
    
    # Get page source length
    page_length = len(driver.page_source)
    print(f"   Page source: {page_length} characters")
    
    # Find an element
    h1_element = driver.find_element("tag name", "h1")
    print(f"   Found heading: {h1_element.text}")
    
    driver.quit()
    print("\n🎉 Selenium is working with Chromium!")
    
except Exception as e:
    print(f"\n❌ Error: {e}")
    print("\nPossible solutions:")
    print("1. Install chromium-chromedriver: sudo apt install chromium-chromedriver")
    print("2. Check if chromium-browser is installed: chromium-browser --version")
    print("3. Try Firefox instead: sudo apt install firefox-esr")

print("\n" + "=" * 50)
