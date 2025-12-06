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
    
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    
    driver.get("https://httpbin.org/html")
    print(f"SUCCESS! Title: {driver.title}")
    
    driver.save_screenshot('/tmp/selenium_test.png')
    print("Screenshot saved to /tmp/selenium_test.png")
    
    driver.quit()
    print("Selenium is working with webdriver-manager!")
    
except Exception as e:
    print(f"Error: {e}")
