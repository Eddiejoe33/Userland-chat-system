#!/usr/bin/env python3
"""
Test if YOU can send emails from your Ubuntu setup
"""

import smtplib
from email.mime.text import MIMEText
from datetime import datetime
import getpass

print("="*60)
print("TESTING YOUR EMAIL AUTOMATION CAPABILITY")
print("="*60)

# Get your email
your_email = input("\nEnter YOUR Gmail address: ").strip()
print("\nNOTE: You need 'App Password', not regular password!")
print("If you don't have one, get it from:")
print("https://myaccount.google.com/apppasswords")
print("(Enable 2-Step Verification first if needed)\n")

app_password = getpass.getpass("Enter your 16-character App Password: ").strip()

# Create email content
current_time = datetime.now().strftime("%H:%M:%S")
message = MIMEText(f"""🎯 TEST EMAIL FROM YOUR PYTHON BOT 🎯

Hello!

This email proves YOUR Ubuntu + Python setup can send emails.

Time sent: {current_time}
From: Your Ubuntu machine
Using: Python smtplib

 THIS MEANS YOU CAN:
 Automate email notifications
 Send client updates
 Build alert systems
 Schedule reports

You're ready to take on client email automation projects!

-- 
Test successful! 🎉
""")

message['Subject'] = f'✅ Your Python Email Bot Works! - {current_time}'
message['From'] = your_email
message['To'] = your_email  # Send to yourself

print(f"\n🚀 Attempting to send email to {your_email}...")
print("(This might take 10-20 seconds)")

try:
    # Connect and send
    server = smtplib.SMTP('smtp.gmail.com', 587, timeout=30)
    server.starttls()
    server.login(your_email, app_password)
    server.send_message(message)
    server.quit()
    
    print("\n" + "="*60)
    print("🎉 SUCCESS! EMAIL SENT!")
    print("="*60)
    print("\n📬 CHECK YOUR INBOX NOW!")
    print("If you don't see it in 1-2 minutes:")
    print("1. Check SPAM folder")
    print("2. Check ALL MAIL folder")
    print("3. Search for 'Python Email Bot'")
    
    print("\n✅ YOUR SETUP IS WORKING!")
    print("You have everything needed for client automation.")
    
except Exception as e:
    print(f"\n❌ ERROR: {str(e)}")
    print("\nCOMMON FIXES:")
    print("1. Use 'App Password' (16 chars), not regular password")
    print("2. Enable 2-Step Verification first")
    print("3. Make sure you're using Gmail (not Yahoo/Hotmail)")
    print("4. Try a different network if blocked")
    print("\nGet App Password:")
    print("1. Go to: https://myaccount.google.com/security")
    print("2. Enable 2-Step Verification")
    print("3. Go to: https://myaccount.google.com/apppasswords")
    print("4. Select 'Mail' > 'Other' > Name it 'Python'")
    print("5. Use the 16-char password shown")

print("="*60)
