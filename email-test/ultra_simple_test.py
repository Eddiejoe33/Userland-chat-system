#!/usr/bin/env python3
"""
Ultra Simple Email Test - No dependencies
"""

import smtplib
from datetime import datetime

print("="*60)
print("ULTRA SIMPLE EMAIL BOT TEST")
print("="*60)

# Get credentials
email = input("\nYour Gmail address: ").strip()
password = input("Gmail App Password (NOT regular password): ").strip()
receiver = input("Send to (press Enter for same): ").strip()
if not receiver:
    receiver = email

# Create message
timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
message = f"""Subject: Python Bot Test from Ubuntu
From: Python Bot <{email}>
To: Tester <{receiver}>


Your Python email automation bot is working!

Test Details:
 Time: {timestamp}
 From: Ubuntu Terminal
 Status: SUCCESSFUL
 Bot: Python SMTP Script

This proves you can:
 Send automated emails
 Schedule notifications
 Build email workflows
 Automate client communications

Check spam folder if not in inbox.

-- 
Test completed successfully.
"""

print(f"\n📧 Sending test email from {email} to {receiver}...")

try:
    # Connect to Gmail SMTP
    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.starttls()  # Secure connection
    server.login(email, password)
    
    # Send email
    server.sendmail(email, receiver, message)
    server.quit()
    
    print("✅ SUCCESS! Email sent!")
    print("✅ Check your INBOX (and spam folder)")
    print("\n" + "="*60)
    print("🎯 YOUR CAPABILITY CONFIRMED!")
    print("You can now:")
    print("1. Send automated emails ✓")
    print("2. Build notification systems ✓")
    print("3. Automate client communications ✓")
    print("="*60)
    
except Exception as e:
    print(f"\n❌ FAILED: {e}")
    print("\nTROUBLESHOOTING:")
    print("1. For Gmail: Use 'App Password', not regular password")
    print("2. Enable 2-Step Verification first")
    print("3. Try: https://myaccount.google.com/apppasswords")
    print("\nGenerate an App Password:")
    print("1. Go to Google Account → Security")
    print("2. Enable 2-Step Verification")
    print("3. Go to 'App passwords'")
    print("4. Generate password for 'Mail'")
    print("5. Use the 16-character password shown")
