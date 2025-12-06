#!/usr/bin/env python3
"""
SIMPLE EMAIL SEND - RIGHT NOW
"""

import smtplib
from email.mime.text import MIMEText
import getpass

print("="*60)
print("📧 EMAIL SEND TEST - RIGHT NOW")
print("="*60)

# Get your credentials
your_email = input("\nEnter YOUR Gmail address: ").strip()
print("\nNOTE: Must use 16-character APP PASSWORD")
print("Get from: https://myaccount.google.com/apppasswords")
print("(Enable 2-Step Verification first if needed)")
print("\nThe password looks like: 'abcd efgh ijkl mnop'")
print("Enter it WITHOUT spaces: 'abcdefghijklmnop'")

app_password = getpass.getpass("\nEnter 16-char App Password: ").strip()

# Remove any spaces if user entered with spaces
app_password = app_password.replace(" ", "")

# VERY simple email
message = MIMEText("""TEST EMAIL FROM YOUR PYTHON BOT!

If you receive this, your email automation WORKS!

You can now:
1. Send automated emails to clients
2. Build notification systems
3. Schedule daily reports
4. Create alert systems

Congratulations! 🎉

-- 
Sent by Python on Ubuntu
""")

message['Subject'] = '✅ Python Email Bot TEST - SUCCESS!'
message['From'] = your_email
message['To'] = your_email

print(f"\n🚀 SENDING TEST EMAIL TO: {your_email}")
print("Please wait 10-20 seconds...")

try:
    # Connect to Gmail
    server = smtplib.SMTP('smtp.gmail.com', 587, timeout=30)
    server.ehlo()
    server.starttls()
    server.ehlo()
    
    # Try to login
    print("🔐 Attempting login...")
    server.login(your_email, app_password)
    print("✅ Login successful!")
    
    # Send email
    print("📤 Sending email...")
    server.send_message(message)
    server.quit()
    
    print("\n" + "="*60)
    print("🎉 SUCCESS! EMAIL SENT!")
    print("="*60)
    print("\n✅ CHECK YOUR EMAIL INBOX NOW!")
    print("   Also check:")
    print("   • SPAM folder")
    print("   • PROMOTIONS tab")
    print("   • ALL MAIL")
    print("\n⏰ It may take 1-2 minutes to arrive.")
    print("\nIf you see it, YOUR AUTOMATION WORKS!")
    
except Exception as e:
    print(f"\n❌ ERROR: {str(e)}")
    print("\n🔧 TROUBLESHOOTING:")
    
    if "BadCredentials" in str(e) or "535" in str(e):
        print("1. Are you using APP PASSWORD (16 chars)?")
        print("2. NOT your regular Gmail password")
        print("3. Enable 2-Step Verification FIRST")
        print("4. Then create App Password")
        print("\nStep-by-step:")
        print("a. Go to: https://myaccount.google.com/security")
        print("b. Enable 2-Step Verification")
        print("c. Go to: https://myaccount.google.com/apppasswords")
        print("d. Select 'Mail' > 'Other' > Name: 'PythonBot'")
        print("e. Copy 16-char password (remove spaces)")
    elif "Timeout" in str(e):
        print("Network timeout. Try again.")
    else:
        print(f"Other error: {e}")

print("\n" + "="*60)
