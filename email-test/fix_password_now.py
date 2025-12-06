#!/usr/bin/env python3
"""
FIX PASSWORD NOW - Step by step
"""

import webbrowser
import time
import os

print("="*70)
print("🔄 GETTING NEW APP PASSWORD - RIGHT NOW")
print("="*70)

print("\n🔍 DIAGNOSIS: Your App Password is EXPIRED or INVALID")
print("   This is COMMON and EASY to fix!")

print("\n📋 Let's fix it step by step:")

# Open the browser
print("\n1. Opening Google App Passwords page...")
webbrowser.open('https://myaccount.google.com/apppasswords')
print("   ✅ Browser opened!")

print("\n2. Please follow these steps in your browser:")
print("   a. Sign in to your Google account")
print("   b. Make sure 2-Step Verification is ON (green)")
print("   c. If not ON, enable it first")
print("   d. Scroll to 'App passwords' section")
print("   e. Click 'Select app' → choose 'Mail'")
print("   f. Click 'Select device' → choose 'Other'")
print("   g. Type name: 'PythonAutomation'")
print("   h. Click 'Generate'")
print("   i. COPY the 16-character password")

print("\n3. Example of what you'll see:")
print("   ┌─────────────────────────────┐")
print("   │ Your new app password is:   │")
print("   │                             │")
print("   │   abcd efgh ijkl mnop       │")
print("   │                             │")
print("   │ Copy this password.         │")
print("   └─────────────────────────────┘")
print("   ↓ Remove spaces when using ↓")
print("   Use: abcdefghijklmnop")

input("\nPress Enter AFTER you have copied the NEW password...")

print("\n" + "="*70)
print("🧪 TESTING NEW PASSWORD")
print("="*70)

# Get the new password
print("\nPaste your NEW 16-character password below:")
print("(It will look like: abcd efgh ijkl mnop)")
print("Enter it WITH or WITHOUT spaces, I'll fix it:")

new_password = input(">>> ").strip()

# Clean the password (remove spaces)
cleaned_password = new_password.replace(" ", "")
print(f"\nCleaned password: {cleaned_password}")
print(f"Length: {len(cleaned_password)} characters")

if len(cleaned_password) != 16:
    print(f"\n❌ ERROR: Should be 16 characters, got {len(cleaned_password)}")
    print("Did you copy the FULL password?")
    exit()

print(f"\nTesting: {cleaned_password[:4]}...{cleaned_password[-4:]}")

# Test the new password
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
    
    # Save the working password
    with open("WORKING_PASSWORD.txt", "w") as f:
        f.write(cleaned_password)
    
    print("\n" + "="*70)
    print("🎉 🎉 🎉 SUCCESS! 🎉 🎉 🎉")
    print("="*70)
    print(f"\n✅ NEW password works: {cleaned_password[:4]}...{cleaned_password[-4:]}")
    print("✅ Test email sent to: joeledwrad949@gmail.com")
    print("✅ Password saved to: WORKING_PASSWORD.txt")
    
    print("\n📬 CHECK YOUR INBOX NOW!")
    print("Look for email with: '🎉 NEW Password Works! Python Bot Ready!'")
    
    print("\n⏰ It may take 1-2 minutes to arrive.")
    print("   Also check SPAM folder if not in inbox.")
    
    print("\n" + "="*70)
    print("🚀 READY FOR AUTOMATION!")
    print("="*70)
    print("\nYou can now run:")
    print("1. Email automation scripts")
    print("2. Scheduled notifications")
    print("3. Client projects")
    print("\nUse this password in all your automation scripts!")
    
except smtplib.SMTPAuthenticationError:
    print("\n❌ Even NEW password failed!")
    print("\nPossible reasons:")
    print("1. 2-Step Verification not enabled")
    print("2. Wrong password copied")
    print("3. Google account security issue")
    
    print("\n🔧 Try this:")
    print("1. Go to: https://myaccount.google.com/security")
    print("2. Make sure 2-Step Verification shows 'ON' (green)")
    print("3. If not, enable it FIRST")
    print("4. THEN generate App Password")
    
except Exception as e:
    print(f"\n❌ Error: {e}")

print("\n" + "="*70)
