print("Checking what works...")

# Test 1: Basic Python
print("1. Python check: OK")

# Test 2: Selenium imports
try:
    from selenium import webdriver
    print("2. Selenium import: OK")
except Exception as e:
    print(f"2. Selenium import: FAILED - {e}")

# Test 3: Webdriver manager
try:
    from webdriver_manager.chrome import ChromeDriverManager
    print("3. Webdriver manager: OK")
except Exception as e:
    print(f"3. Webdriver manager: FAILED - {e}")

# Test 4: Try to download driver
try:
    from webdriver_manager.chrome import ChromeDriverManager
    manager = ChromeDriverManager()
    print(f"4. Driver URL: {manager.get_url()}")
except Exception as e:
    print(f"4. Driver check: FAILED - {e}")

print("\nSummary: Use web scraping instead of Selenium!")
