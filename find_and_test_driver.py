import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

print("Searching for chromedriver...")
# Common locations to check
possible_paths = [
    '/usr/bin/chromedriver',
    '/usr/lib/chromium-browser/chromedriver',
    '/usr/local/bin/chromedriver',
    '/snap/bin/chromium.chromedriver' # If installed via snap
]

found_path = None
for path in possible_paths:
    if os.path.exists(path):
        found_path = path
        print(f"✓ Found driver at: {path}")
        break

if not found_path:
    print("✗ Driver not found. Attempting to find with system command...")
    # Try a broader search
    import subprocess
    try:
        result = subprocess.run(['which', 'chromedriver'], capture_output=True, text=True)
        if result.returncode == 0:
            found_path = result.stdout.strip()
            print(f"✓ Found via 'which': {found_path}")
    except:
        pass

if not found_path:
    print("Chromedriver not found. Please ensure 'chromium-chromedriver' is installed.")
    print("Try: sudo apt install --reinstall chromium-chromedriver")
    exit(1)

# Test the found driver
print(f"\nTesting with driver at: {found_path}")
options = Options()
options.add_argument('--headless')
options.add_argument('--no-sandbox')
options.add_argument('--disable-dev-shm-usage')

try:
    service = Service(found_path)
    driver = webdriver.Chrome(service=service, options=options)
    driver.get("https://httpbin.org/html")
    print(f"✅ SUCCESS! Page title: {driver.title}")
    driver.quit()
except Exception as e:
    print(f"❌ Test failed with error: {e}")
