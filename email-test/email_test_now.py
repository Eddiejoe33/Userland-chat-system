#!/usr/bin/env python3
"""
Simple Email Test - SMTP is built into Python
"""

import smtplib
from email.mime.text import MIMEText
from datetime import datetime
import getpass

print("="*50)
print("EMAIL AUTOMATION CAPABILITY TEST")
print("="*50)

# Get your email details
your_email = input("\nYour Gmail address: ").strip()
print("\n⚠️  IMPORTANT: Use Gmail 'App Password', NOT your regular password!")
print("   Get it from: https://myaccount.google.com/apppasswords")
print("   (Enable 2-Step Verification first if needed)\n")
app_password = getpass.getpass("Gmail App Password (16 chars): ").strip()

# Send to yourself
recipient = your_email

# Create the email
current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
message = MIMEText(f"""🎉 SUCCESS! Your Python Email Bot is Working! 🎉

This email proves that your Ubuntu + Python setup can send automated emails.

Details:
 Time: {current_time}
 From: Python 3.10.12 on Ubuntu 22.04
 Using: Built-in smtplib module
 Status: ✅ WORKING PERFECTLY

You can now build:
 Email notifications
 Automated alerts
 Client communication systems
 Scheduled reports

Next step: Apply this to your client project!

-- 
Automated by your Python script
""")

message['Subject'] = f'✅ Python Email Bot Test - {current_time}'
message['From'] = your_email
message['To'] = recipient

print(f"\n📧 Attempting to send email from {your_email}...")

try:
    # Connect to Gmail SMTP
    with smtplib.SMTP('smtp.gmail.com', 587) as server:
        server.starttls()  # Secure the connection
        server.login(your_email, app_password)
        server.send_message(message)
    
    print("\n" + "="*50)
    print("🎉 SUCCESS! Email sent!")
    print("="*50)
    print("\n✅ CHECK YOUR INBOX NOW!")
    print("   Also check SPAM folder if not in inbox")
    print("\n🎯 Your setup is PERFECT for client email automation!")
    print("\nYou have:")
    print("✓ Python 3.10.12 (modern version)")
    print("✓ Ubuntu 22.04 LTS (stable)")
    print("✓ Working SMTP connection")
    print("✓ All tools needed for automation")
    print("="*50)
    
except Exception as e:
    print(f"\n❌ ERROR: {e}")
    print("\nTroubleshooting steps:")
    print("1. Are you using an 'App Password' (16 chars)?")
    print("2. NOT your regular Google password")
    print("3. Enable 2-Step Verification first:")
    print("   https://myaccount.google.com/security")
    print("4. Then create App Password:")
    print("   https://myaccount.google.com/apppasswords")
    print("5. Select 'Mail' as app, 'Other' as device")
    print("6. Name it 'Python Bot'")
