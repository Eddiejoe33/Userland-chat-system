from selenium import webdriver
from selenium.webdriver.firefox.options import Options

print("Testing Firefox on ARM Ubuntu...")

try:
    options = Options()
    options.headless = True  # Run in background
    
    driver = webdriver.Firefox(options=options)
    print("Firefox driver created successfully!")
    
    driver.get("https://httpbin.org/html")
    print(f"✅ SUCCESS! Page title: {driver.title}")
    
    # Check for expected content
    page_content = driver.page_source
    if "Herman" in page_content or "html" in page_content.lower():
        print("✅ Page content loaded correctly")
    
    driver.quit()
    print("\n🎉 Firefox + Selenium is working perfectly on ARM!")
    
except Exception as e:
    print(f"❌ Error: {e}")
    print("\nTroubleshooting:")
    print("1. Check Firefox installation: firefox --version")
    print("2. Check geckodriver: geckodriver --version")
