from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.firefox.options import Options

print("Testing Firefox with webdriver-manager...")

try:
    options = Options()
    options.headless = True
    
    service = Service(GeckoDriverManager().install())
    driver = webdriver.Firefox(service=service, options=options)
    
    driver.get("https://httpbin.org/html")
    print(f"SUCCESS! Title: {driver.title}")
    
    driver.quit()
    print("Firefox Selenium is working!")
    
except Exception as e:
    print(f"Error: {e}")
    print("\nTrying manual download...")
    
    # Manual approach
    try:
        from selenium.webdriver.firefox.options import Options
        from selenium.webdriver.firefox.service import Service
        
        options = Options()
        options.headless = True
        
        # Use existing geckodriver
        service = Service('/usr/local/bin/geckodriver')
        driver = webdriver.Firefox(service=service, options=options)
        
        driver.get("https://httpbin.org")
        print(f"Manual success! Title: {driver.title}")
        driver.quit()
    except Exception as e2:
        print(f"Manual also failed: {e2}")
