from selenium import webdriver
from selenium.webdriver.firefox.options import Options

print("Quick Firefox Test")
try:
    options = Options()
    options.add_argument('-headless')
    
    driver = webdriver.Firefox(options=options)
    driver.get("https://httpbin.org/html")
    print(f"✅ Firefox SUCCESS! Title: {driver.title}")
    
    h1 = driver.find_element("tag name", "h1")
    print(f"✅ Found: {h1.text}")
    
    driver.quit()
    print("\n🎉 Firefox Selenium is READY!")
except Exception as e:
    print(f"❌ Error: {e}")
