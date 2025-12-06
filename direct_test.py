from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import os

print("Direct driver test...")

# Try common ChromeDriver locations
possible_paths = [
    '/data/data/com.termux/files/usr/bin/chromedriver',
    '/data/data/com.termux/files/home/.local/bin/chromedriver',
    '/data/data/com.termux/files/home/chromedriver',
    '/usr/local/bin/chromedriver',
    '/usr/bin/chromedriver',
]

for path in possible_paths:
    if os.path.exists(path):
        print(f"Found ChromeDriver at: {path}")
        try:
            service = Service(executable_path=path)
            options = Options()
            options.add_argument('--headless')
            
            driver = webdriver.Chrome(service=service, options=options)
            driver.get("https://httpbin.org")
            print(f"✅ Works with driver at: {path}")
            print(f"Title: {driver.title}")
            driver.quit()
            break
        except Exception as e:
            print(f"❌ Failed with {path}: {e}")
            continue
else:
    print("No ChromeDriver found in common locations")
