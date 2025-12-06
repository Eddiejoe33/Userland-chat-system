#!/usr/bin/env python3
"""
DEBUG EMAIL CONNECTION
"""

import smtplib
import socket
import ssl

print("="*60)
print("🔧 DEBUGGING EMAIL CONNECTION")
print("="*60)

your_email = input("\nYour Gmail: ").strip()
app_password = input("App Password (16 chars, no spaces): ").strip().replace(" ", "")

print(f"\nTesting connection for: {your_email}")

tests = [
    ("1. Testing network to Gmail...", 
     lambda: socket.create_connection(('smtp.gmail.com', 587), timeout=10)),
    
    ("2. Testing SMTP connection...",
     lambda: smtplib.SMTP('smtp.gmail.com', 587, timeout=10)),
    
    ("3. Testing TLS/SSL...",
     lambda: ssl.create_default_context()),
    
    ("4. Testing login...",
     lambda: smtplib.SMTP('smtp.gmail.com', 587).starttls().login(your_email, app_password))
]

for i, (test_name, test_func) in enumerate(tests, 1):
    print(f"\n{test_name}")
    try:
        result = test_func()
        if i == 4:  # Login test
            print(f"   ✅ LOGIN SUCCESSFUL!")
            print(f"   🎉 YOUR CREDENTIALS WORK!")
            result.quit()  # Close connection
        else:
            if i == 1:
                result.close()
                print(f"   ✅ Network connection works")
            elif i == 2:
                result.quit()
                print(f"   ✅ SMTP connection works")
            else:
                print(f"   ✅ Test passed")
                
    except Exception as e:
        print(f"   ❌ Failed: {e}")
        
        if i == 4 and ("BadCredentials" in str(e) or "535" in str(e)):
            print(f"\n🔑 CREDENTIAL ISSUE DETECTED")
            print(f"Your App Password might be wrong or expired.")
            print(f"\nGet NEW App Password:")
            print(f"1. Go to: https://myaccount.google.com/apppasswords")
            print(f"2. Generate NEW password for 'Mail'")
            print(f"3. Use the NEW 16-char password")
            print(f"4. Old passwords sometimes expire")
        
        break  # Stop if any test fails

print("\n" + "="*60)
print("🎯 DIAGNOSIS COMPLETE")
print("="*60)
