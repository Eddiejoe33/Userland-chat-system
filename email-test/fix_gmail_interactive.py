#!/usr/bin/env python3
"""
Interactive Gmail Fix Guide
"""

print("="*70)
print("🛠️ INTERACTIVE GMAIL FIX")
print("="*70)

print("\nLet's fix your Gmail credentials step by step.")
print("\nPlease open a web browser and follow along.")

input("\nPress Enter when you have browser open...")

steps = [
    ("1. Go to Google Account Security", "https://myaccount.google.com/security"),
    ("2. Enable 2-Step Verification", "Click '2-Step Verification' and turn ON"),
    ("3. Verify with phone", "Follow prompts with your phone"),
    ("4. Go to App Passwords", "https://myaccount.google.com/apppasswords"),
    ("5. Generate New Password", "Select: App='Mail', Device='Other', Name='PythonBot'"),
    ("6. Copy 16-char Password", "Copy the password shown (like 'abcd efgh ijkl mnop')"),
    ("7. Remove spaces", "Remove spaces: 'abcdefghijklmnop'"),
    ("8. Test in Python", "Use this password in your script")
]

for i, (step, instruction) in enumerate(steps, 1):
    print(f"\n{step}:")
    print(f"   {instruction}")
    
    if i < len(steps):
        cont = input(f"\nDone with step {i}? (Press Enter to continue): ")

print("\n" + "="*70)
print("🔑 TEST YOUR NEW PASSWORD")
print("="*70)

print("\nNow let's test with a simple command:")
print('''
python3 -c "
import smtplib
email = input('Your Gmail: ')
password = input('16-char App Password (no spaces): ')
try:
    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.starttls()
    server.login(email, password)
    print('✅ LOGIN SUCCESSFUL!')
    server.quit()
except Exception as e:
    print(f'❌ Failed: {e}')
"
''')

print("\nIf login succeeds, your automation will work!")
print("\nIf it still fails, use Mailgun (free) instead.")
print("Many professionals prefer API services over Gmail SMTP.")

print("\n" + "="*70)
print("💼 PROFESSIONAL ADVICE")
print("="*70)
print("\nFor CLIENT work, recommend:")
print("1. Mailgun (5,000 emails/month free) - Best for testing")
print("2. SendGrid (100/day free) - Good deliverability")
print("3. AWS SES (62,000/month free first year) - Enterprise")
print("\nGmail SMTP is for personal use, not professional automation.")
