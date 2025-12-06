#!/usr/bin/env python3
"""
FINAL PASSWORD TEST - Complete and working
"""

print("="*70)
print("🔑 FINAL APP PASSWORD TEST")
print("="*70)

print("\nYour OLD password 'szpnssreutuhtiga' is EXPIRED.")
print("You need a NEW App Password.")

print("\n📋 GET NEW PASSWORD:")
print("1. Go to: https://myaccount.google.com/apppasswords")
print("2. Make sure 2-Step Verification is ON")
print("3. Generate NEW password for 'Mail' app")
print("4. Copy the 16-character password")
print("5. Remove spaces when using")

print("\nExample:")
print("You see:    abcd efgh ijkl mnop")
print("You use:    abcdefghijklmnop")

# Get new password
new_password = input("\nPaste your NEW 16-char password (with or without spaces): ").strip()

# Clean it
cleaned_password = new_password.replace(" ", "")
print(f"\nCleaned password: {cleaned_password}")
print(f"Length: {len(cleaned_password)} characters")

if len(cleaned_password) != 16:
    print(f"❌ ERROR: Should be 16 chars, got {len(cleaned_password)}")
    exit()

print(f"\nTesting: {cleaned_password[:4]}...{cleaned_password[-4:]}")

# Test it
import smtplib

try:
    print("\n🔧 Testing NEW password...")
    
    print("1. Connecting to Gmail...")
    server = smtplib.SMTP('smtp.gmail.com', 587)
    
    print("2. Starting TLS...")
    server.starttls()
    
    print("3. Logging in...")
    server.login('joeledwrad949@gmail.com', cleaned_password)
    print("   ✅ ✅ ✅ LOGIN SUCCESSFUL! ✅ ✅ ✅")
    
    print("4. Sending test email...")
    message = """From: joeledwrad949@gmail.com
To: joeledwrad949@gmail.com
Subject: 🎉 NEW Password Works! Python Bot Ready!

CONGRATULATIONS! 🎊

Your NEW App Password works perfectly!

This means:
 Your Python email automation is WORKING
 You can send automated emails
 You're ready for client projects
 All systems are GO!

You'll receive this email in 1-2 minutes.

Next: Build client automation systems!

-- 
Python Automation Bot
Powered by NEW App Password
"""
    server.sendmail('joeledwrad949@gmail.com', 'joeledwrad949@gmail.com', message)
    server.quit()
    
    print("   ✅ Test email sent!")
    
    # Save password
    with open("WORKING_APP_PASSWORD.txt", "w") as f:
        f.write(cleaned_password)
    
    print("\n" + "="*70)
    print("🎉 🎉 🎉 SUCCESS! 🎉 🎉 🎉")
    print("="*70)
    print(f"\n✅ NEW password: {cleaned_password}")
    print("✅ Saved to: WORKING_APP_PASSWORD.txt")
    print("✅ Test email sent to your inbox!")
    
    print("\n📬 CHECK YOUR EMAIL NOW!")
    print("Look for: '🎉 NEW Password Works! Python Bot Ready!'")
    
except smtplib.SMTPAuthenticationError as e:
    print(f"\n❌ LOGIN FAILED: {e}")
    print("\nPossible reasons:")
    print("1. 2-Step Verification not enabled")
    print("2. Wrong password copied")
    print("3. Try generating ANOTHER new password")
    
except Exception as e:
    print(f"\n❌ Error: {type(e).__name__}: {e}")

print("\n" + "="*70)
