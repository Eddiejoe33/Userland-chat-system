import smtplib
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import time

# Get credentials from environment variables
SENDER_EMAIL = os.getenv("EMAIL_USER")
APP_PASSWORD = os.getenv("EMAIL_PASS")

# Debug print to check credentials
print("DEBUG: Sender email:", SENDER_EMAIL)
print("DEBUG: App Password length:", len(APP_PASSWORD) if APP_PASSWORD else "None")

if not SENDER_EMAIL or not APP_PASSWORD:
    print("Error: EMAIL_USER or EMAIL_PASS environment variable not set.")
    exit()

def send_email(receiver, subject, message):
    msg = MIMEMultipart()
    msg["From"] = SENDER_EMAIL
    msg["To"] = receiver
    msg["Subject"] = subject
    msg.attach(MIMEText(message, "plain"))
    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(SENDER_EMAIL, APP_PASSWORD)
        server.sendmail(SENDER_EMAIL, receiver, msg.as_string())
        server.quit()
        print(f"Email sent to {receiver}")
    except smtplib.SMTPAuthenticationError:
        print("Failed: Check Gmail App Password or email.")
    except Exception as e:
        print(f"Failed to send email: {e}")

# Test reminder
reminders = [
    {"email": "someone@example.com", "subject": "Reminder", "message": "Don't forget today's task!"}
]

print("Email reminder bot running...")

while True:
    for r in reminders:
        send_email(r["email"], r["subject"], r["message"])
    time.sleep(60)