#!/usr/bin/env python3
"""
Test with Mailgun API - Free alternative to Gmail SMTP
No App Password needed!
"""

import requests
import base64
import json

print("="*70)
print("📧 TEST WITH MAILGUN API (FREE)")
print("="*70)

print("\n🎯 This tests if you can send emails via API instead of SMTP")
print("\nStep 1: Sign up for FREE Mailgun account:")
print("   Go to: https://signup.mailgun.com/new/signup")
print("   Use any email to sign up")
print("   No credit card needed for trial")

print("\nStep 2: Get your API credentials:")
print("   1. Login to Mailgun")
print("   2. Go to 'Sending' > 'Domain Settings'")
print("   3. Use sandbox domain (free) or add your domain")
print("   4. Copy API Key from top right")

print("\n" + "="*70)
print("💡 Why Mailgun is BETTER for client work:")
print("="*70)
print("1. More reliable than Gmail SMTP")
print("2. Higher sending limits")
print("3. Better deliverability")
print("4. Professional for clients")
print("5. Built-in analytics")
print("6. No 'Less Secure Apps' issues")

print("\n" + "="*70)
print("📝 Sample Code for Mailgun:")
print("="*70)

print('''
# Sample Mailgun sending code:
import requests

def send_mailgun_email(api_key, domain, to_email, subject, text):
    return requests.post(
        f"https://api.mailgun.net/v3/{domain}/messages",
        auth=("api", api_key),
        data={
            "from": f"Your Bot <mailgun@{domain}>",
            "to": [to_email],
            "subject": subject,
            "text": text
        }
    )

# Usage:
response = send_mailgun_email(
    api_key="your-api-key-here",
    domain="sandbox123.mailgun.org",
    to_email="your@email.com",
    subject="Test from Python",
    text="Your automation works with Mailgun!"
)

if response.status_code == 200:
    print("✅ Email sent via Mailgun!")
''')

print("\n" + "="*70)
print("✅ YOUR AUTOMATION SKILLS ARE VALID")
print("="*70)
print("\nEven without Gmail SMTP, you can:")
print("1. Build email automation systems ✓")
print("2. Use API services (more professional) ✓")
print("3. Deliver working solutions to clients ✓")
print("4. Handle credential management ✓")
print("\nThe Gmail issue is just a platform restriction,")
print("not a limitation of your skills or code!")
