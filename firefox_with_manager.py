from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.firefox.options import Options
from webdriver_manager.firefox import GeckoDriverManager

print("=== Testing Firefox with webdriver-manager ===")

try:
    # 1. Let webdriver-manager download and install geckodriver
    print("1. Installing geckodriver via webdriver-manager...")
    driver_path = GeckoDriverManager().install()
    print(f"   ✓ Geckodriver installed at: {driver_path}")
    
    # 2. Create service with the downloaded driver
    service = Service(driver_path)
    
    # 3. Set up Firefox options
    options = Options()
    options.add_argument('-headless')  # Run without GUI
    options.add_argument('--no-sandbox')
    
    # 4. Start Firefox
    print("2. Starting Firefox...")
    driver = webdriver.Firefox(service=service, options=options)
    
    # 5. Test connection
    print("3. Testing web connection...")
    driver.get("https://httpbin.org/html")
    print(f"   ✓ Connected! Page title: {driver.title}")
    
    # 6. Find an element
    h1 = driver.find_element("tag name", "h1")
    print(f"   ✓ Found page heading: {h1.text}")
    
    # 7. Clean up
    driver.quit()
    print("\n🎉 FIREFOX SELENIUM IS WORKING!")
    
except Exception as e:
    print(f"\n❌ Error: {e}")
    print("\nTroubleshooting:")
    print("1. Check if webdriver-manager is installed: pip list | grep webdriver")
    print("2. Try: pip install --upgrade webdriver-manager")
    print("3. Check internet connection")
