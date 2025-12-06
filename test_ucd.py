import undetected_chromedriver as uc
import time

print("Testing undetected-chromedriver...")

try:
    # Set up options
    options = uc.ChromeOptions()
    
    # Essential arguments for Userland/Android
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    
    # Try headless first
    options.add_argument('--headless')
    
    # Add user agent
    options.add_argument('--user-agent=Mozilla/5.0 (X11; Linux armv7l) AppleWebKit/537.36')
    
    print("Starting browser...")
    driver = uc.Chrome(options=options)
    
    print("Loading page...")
    driver.get("https://httpbin.org/html")
    
    print(f"✅ SUCCESS! Title: {driver.title}")
    print(f"URL: {driver.current_url}")
    
    # Get page source length
    page_length = len(driver.page_source)
    print(f"Page size: {page_length} characters")
    
    # Try to find an element
    try:
        h1 = driver.find_element("tag name", "h1")
        print(f"Found H1: {h1.text}")
    except:
        print("Could not find H1 (might be headless issue)")
    
    # Take screenshot if headless works
    try:
        driver.save_screenshot("test_screenshot.png")
        print("Screenshot saved: test_screenshot.png")
    except:
        print("Could not take screenshot")
    
    driver.quit()
    print("\n🎉 UNDETECTED CHROMEDRIVER IS WORKING!")
    
except Exception as e:
    print(f"❌ Error: {e}")
    
    # Try without headless
    print("\nTrying without headless...")
    try:
        options = uc.ChromeOptions()
        options.add_argument('--no-sandbox')
        driver = uc.Chrome(options=options)
        driver.get("about:blank")
        print("✅ Success without headless!")
        print(f"Browser: {driver.capabilities['browserName']}")
        driver.quit()
    except Exception as e2:
        print(f"❌ Also failed: {e2}")
