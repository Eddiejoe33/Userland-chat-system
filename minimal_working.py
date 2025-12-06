#!/usr/bin/env python3
"""
Minimal Selenium test that should work
"""
import os
os.environ['DISPLAY'] = ':0'  # Set display for headless

from selenium import webdriver
from selenium.webdriver.chrome.options import Options

print("Minimal Selenium Test")

try:
    # Minimal options
    options = Options()
    options.add_argument('--no-sandbox')  # Most important!
    options.add_argument('--disable-dev-shm-usage')
    
    # Don't specify paths, let Selenium find them
    driver = webdriver.Chrome(options=options)
    
    # Very simple test
    driver.get("about:blank")
    print(f"✅ Browser started: {driver.name}")
    
    # Get some info
    caps = driver.capabilities
    print(f"   Version: {caps.get('browserVersion', 'unknown')}")
    print(f"   Platform: {caps.get('platformName', 'unknown')}")
    
    driver.quit()
    print("\n🎉 MINIMAL TEST SUCCESS!")
    
except Exception as e:
    print(f"❌ Error: {e}")
    
    # Provide specific help based on error
    error_str = str(e).lower()
    if "chromedriver" in error_str:
        print("\nChromedriver issue. Check:")
        print("1. ls -la /usr/bin/chromedriver")
        print("2. file /usr/bin/chromedriver")
        print("3. If script: cat /usr/bin/chromedriver | head -3")
    elif "permission" in error_str:
        print("\nPermission issue. Try:")
        print("sudo chmod 755 /usr/bin/chromedriver")
    elif "executable" in error_str:
        print("\nExecutable format error. Your chromedriver might be wrong architecture.")
        print("Use system chromedriver or install correct ARM version.")
