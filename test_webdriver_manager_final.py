from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options

print("Testing webdriver-manager...")

try:
    options = Options()
    options.add_argument('--headless')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    
    # This downloads ChromeDriver automatically
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    
    driver.get("https://httpbin.org/html")
    print(f"✅ SUCCESS! Title: {driver.title}")
    
    # Take screenshot
    driver.save_screenshot('/tmp/selenium_success.png')
    print("✓ Screenshot saved to /tmp/selenium_success.png")
    
    driver.quit()
    print("\n🎉 Selenium is working with webdriver-manager!")
    
except Exception as e:
    print(f"❌ Error: {e}")
    print("\nTrying alternative...")
    
    # Try Firefox
    try:
        from selenium.webdriver.firefox.service import Service as FirefoxService
        from webdriver_manager.firefox import GeckoDriverManager
        from selenium.webdriver.firefox.options import Options as FirefoxOptions
        
        options = FirefoxOptions()
        options.headless = True
        
        service = FirefoxService(GeckoDriverManager().install())
        driver = webdriver.Firefox(service=service, options=options)
        
        driver.get("http
pip install webdriver-manager

cat > test_webdriver_manager_final.py << 'EOF'
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options

print("Testing webdriver-manager...")

try:
    options = Options()
    options.add_argument('--headless')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    
    # This downloads ChromeDriver automatically
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    
    driver.get("https://httpbin.org/html")
    print(f"✅ SUCCESS! Title: {driver.title}")
    
    # Take screenshot
    driver.save_screenshot('/tmp/selenium_success.png')
    print("✓ Screenshot saved to /tmp/selenium_success.png")
    
    driver.quit()
    print("\n🎉 Selenium is working with webdriver-manager!")
    
except Exception as e:
    print(f"❌ Error: {e}")
    print("\nTrying alternative...")
    
    # Try Firefox
    try:
        from selenium.webdriver.firefox.service import Service as FirefoxService
        from webdriver_manager.firefox import GeckoDriverManager
        from selenium.webdriver.firefox.options import Options as FirefoxOptions
        
        options = FirefoxOptions()
        options.headless = True
        
        service = FirefoxService(GeckoDriverManager().install())
        driver = webdriver.Firefox(service=service, options=options)
        
        driver.get("https://httpbin.org")
        print(f"✅ Firefox works! Title: {driver.title}")
        driver.quit()
    except Exception as e2:
        print(f"❌ Firefox also failed: {e2}")
