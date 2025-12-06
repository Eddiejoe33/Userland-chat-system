from selenium import webdriver
from selenium.webdriver.chrome.options import Options

print("Testing Chromium...")

try:
    options = Options()
    options.binary_location = '/usr/bin/chromium-browser'
    
    # Try without headless first to see if browser opens
    driver = webdriver.Chrome(options=options)
    print("Chromium driver created!")
    
    driver.get("https://httpbin.org")
    print(f"✅ Title: {driver.title}")
    
    driver.quit()
    print("✅ Test passed!")
    
except Exception as e:
    print(f"❌ Error: {e}")
