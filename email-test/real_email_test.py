#!/usr/bin/env python3
"""
REAL EMAIL TEST - Sends actual emails to your address
"""

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
import time
import getpass

print("="*70)
print("🏁 REAL EMAIL AUTOMATION TEST - STARTING NOW 🏁")
print("="*70)

# Get your credentials
print("\n📝 Enter your email details:")
your_email = input("Your Gmail address: ").strip()
print("\n🔐 Enter your 16-character App Password")
print("   (NOT your regular Gmail password)")
print("   Get from: https://myaccount.google.com/apppasswords")
app_password = getpass.getpass("App Password: ").strip()

print(f"\n📧 Will send test emails to: {your_email}")
print("   (Sending to yourself for testing)")

# Define test scenarios
test_emails = [
    {
        "name": "Welcome Email Test",
        "subject": "🎉 WELCOME: Your Python Bot is Working!",
        "body": """Hello!

CONGRATULATIONS! 🎊

This is your FIRST automated email sent by your Python bot.

 WHAT THIS PROVES:
1. Your Python code can send emails
2. Your Ubuntu setup works for automation
3. Your App Password is configured correctly
4. You can build client email automation systems

Time sent: {time}

Next steps:
1. Check your SPAM folder if not in inbox
2. Reply to test threading
3. Run more advanced tests

-- 
Sent by your Python Automation Bot
Powered by Ubuntu + Python
"""
    },
    {
        "name": "Alert Notification Test", 
        "subject": "⚠️ ALERT: System Test Notification",
        "body": """🚨 ALERT NOTIFICATION - TEST

This is a test alert notification from your automation system.

System: Python Email Bot
Status: FUNCTIONAL
Time: {time}
Priority: HIGH

This simulates the type of alert you could send to clients:
 Server downtime alerts
 Payment reminders
 Security notifications
 Status updates

-- 
Automated Alert System
Test Successful ✅
"""
    },
    {
        "name": "Daily Report Test",
        "subject": "📊 REPORT: Daily Automation Test {date}",
        "body": """DAILY TEST REPORT
====================

Date: {date}
Time: {time}
System: Email Automation Bot
Status: ALL TESTS PASSING

 Email delivery: SUCCESSFUL
 System performance: OPTIMAL
 Automation ready: YES

 Send welcome emails
 Send alert notifications  
 Send daily reports
 Send reminders
 Personalize content
 Schedule automation

This report shows your system can generate and send automated reports.

-- 
Automated Reporting System
"""
    }
]

print(f"\n🚀 Preparing to send {len(test_emails)} test emails...")
print("-" * 70)

success_count = 0

for i, email_data in enumerate(test_emails, 1):
    print(f"\n📨 Email {i}/{len(test_emails)}: {email_data['name']}")
    print("   Status: SENDING...")
    
    try:
        # Create email
        msg = MIMEMultipart()
        msg['From'] = your_email
        msg['To'] = your_email
        msg['Subject'] = email_data['subject'].format(date=datetime.now().strftime("%Y-%m-%d"))
        
        # Add body with timestamp
        current_time = datetime.now().strftime("%H:%M:%S")
        current_date = datetime.now().strftime("%Y-%m-%d")
        body = email_data['body'].format(time=current_time, date=current_date)
        
        msg.attach(MIMEText(body, 'plain'))
        
        # Send it!
        server = smtplib.SMTP('smtp.gmail.com', 587, timeout=30)
        server.starttls()
        server.login(your_email, app_password)
        server.send_message(msg)
        server.quit()
        
        print(f"   ✅ SUCCESS: Email {i} sent!")
        success_count += 1
        
        # Wait 3 seconds between emails
        if i < len(test_emails):
            print("   ⏳ Waiting 3 seconds before next email...")
            time.sleep(3)
        
    except Exception as e:
        print(f"   ❌ FAILED: {e}")
        print("   Continuing with next test...")

print("\n" + "="*70)
print("🎯 TEST RESULTS SUMMARY")
print("="*70)
print(f"Total attempts: {len(test_emails)}")
print(f"Successful: {success_count}")
print(f"Failed: {len(test_emails) - success_count}")

if success_count > 0:
    print("\n🎉 🎉 🎉 CONGRATULATIONS! 🎉 🎉 🎉")
    print(f"Check your email: {your_email}")
    print("Look for:")
    print("1. Welcome email with 🎉 in subject")
    print("2. Alert email with ⚠️ in subject")  
    print("3. Report email with 📊 in subject")
    print("\n🔍 Check these folders if not in inbox:")
    print("   • SPAM folder")
    print("   • PROMOTIONS tab")
    print("   • ALL MAIL")
    print("\n✅ YOUR EMAIL AUTOMATION SYSTEM WORKS!")
    print("You are NOW READY for client work!")
else:
    print("\n⚠️ No emails were sent successfully.")
    print("\nTroubleshooting:")
    print("1. Use 16-char App Password (not regular password)")
    print("2. Enable 2-Step Verification first")
    print("3. Check: https://myaccount.google.com/apppasswords")
    print("4. Make sure you're using Gmail")

print("\n" + "="*70)
print("💡 Next: Run your client project with real data!")
print("="*70)
