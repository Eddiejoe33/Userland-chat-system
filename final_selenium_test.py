import os
import subprocess
import sys
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

print("=" * 60)
print("FINAL SELENIUM TEST - Working around snap issues")
print("=" * 60)

# First, let's find the actual binaries
print("\n1. Finding actual browser and driver...")

# Check if chromedriver is a script
chromedriver_path = '/usr/bin/chromedriver'
if os.path.exists(chromedriver_path):
    with open(chromedriver_path, 'r') as f:
        first_line = f.readline()
        if first_line.startswith('#!/'):
            print(f"   ⚠️ chromedriver is a script")
            # Read what it does
            content = f.read(500)
            if 'snap' in content or 'chromium.chromedriver' in content:
                print("   It points to snap. Looking for alternatives...")
                # Try to find actual binary
                alt_paths = [
                    '/usr/lib/chromium-browser/chromedriver',
                    '/snap/bin/chromium.chromedriver'
                ]
                for alt in alt_paths:
                    if os.path.exists(alt):
                        chromedriver_path = alt
                        print(f"   Using alternative: {alt}")
                        break

# Find chromium browser
browser_paths = [
    '/usr/bin/chromium-browser',
    '/usr/lib/chromium-browser/chromium-browser',
    '/snap/bin/chromium'
]

browser_path = None
for path in browser_paths:
    if os.path.exists(path):
        browser_path = path
        print(f"   Browser found at: {path}")
        break

if not browser_path:
    print("   ❌ No browser found")
    print("   Try: sudo apt install --reinstall chromium-browser")
    sys.exit(1)

print(f"\n2. Testing with:")
print(f"   Browser: {browser_path}")
print(f"   Driver: {chromedriver_path}")

# Try multiple approaches
approaches = [
    {"name": "With service and explicit paths", "use_service": True, "set_paths": True},
    {"name": "Without service (let Selenium handle)", "use_service": False, "set_paths": True},
    {"name": "Minimal options only", "use_service": False, "set_paths": False},
]

for i, approach in enumerate(approaches, 1):
    print(f"\n3.{i} Trying: {approach['name']}")
    
    try:
        options = Options()
        
        if approach['set_paths']:
            options.binary_location = browser_path
        
        # Essential arguments
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        options.add_argument('--disable-gpu')
        
        # Try headless (comment out if you want to see browser)
        options.add_argument('--headless=new')  # New headless mode
        
        if approach['use_service']:
            service = Service(
                executable_path=chromedriver_path,
                service_args=['--verbose']
            )
            service.start_timeout = 30
            driver = webdriver.Chrome(service=service, options=options)
        else:
            # Let Selenium auto-detect
            if approach['set_paths']:
                # Set environment variables
                os.environ['CHROMEDRIVER_PATH'] = chromedriver_path
                os.environ['CHROMIUM_BIN'] = browser_path
            
            driver = webdriver.Chrome(options=options)
        
        # Quick test
        driver.get("https://httpbin.org/html")
        title = driver.title
        print(f"   ✅ SUCCESS! Title: {title}")
        
        # Verify page loaded
        h1 = driver.find_element("tag name", "h1")
        print(f"   ✅ Page content: {h1.text[:50]}...")
        
        driver.quit()
        
        print(f"\n🎉 SELENIUM IS WORKING!")
        print(f"Approach that worked: {approach['name']}")
        sys.exit(0)  # Exit on success
        
    except Exception as e:
        error_msg = str(e)
        print(f"   ❌ Failed: {error_msg[:100]}")
        
        # Check for specific errors
        if "snap" in error_msg.lower():
            print("   This looks like a snap-related error")
        if "permission" in error_msg.lower():
            print("   Permission issue, try: sudo chmod 755 /usr/bin/chromedriver")

print("\n" + "=" * 60)
print("ALL APPROACHES FAILED")
print("\nRECOMMENDED SOLUTION:")
print("1. Remove snap integration:")
print("   sudo apt remove chromium-browser chromium-chromedriver")
print("   sudo apt autoremove")
print("2. Download Chromium directly:")
print("   wget http://ports.ubuntu.com/pool/universe/c/chromium-browser/chromium-browser_*.deb")
print("   sudo apt install ./chromium-browser_*.deb")
print("3. OR use Firefox (easier):")
print("   sudo apt install firefox-esr firefox-geckodriver")
print("=" * 60)
