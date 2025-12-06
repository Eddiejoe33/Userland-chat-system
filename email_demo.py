import smtplib
import ssl
from email.message import EmailMessage

# Your Gmail and App Password
EMAIL_ADDRESS = "Zacharylflores5@gmail.com"  # your Gmail
EMAIL_PASSWORD = "tydjxrsujtipmrlq"         # your App Password

# List of recipients
recipients = [
    {"email": "Joeledward949@gmail.com", "name": "Edward"},
    {"email": "Bashcom85@gmail.com", "name": "Bash"}
]

# Email subject and body
SUBJECT = "Test Email from Automation Demo"
BODY = "Hi {name},\n\nThis is a test email from my automation demo!"

# Send emails
for recipient in recipients:
    recipient_email = recipient["email"]
    recipient_name = recipient["name"]

    # Compose email
    msg = EmailMessage()
    msg['Subject'] = SUBJECT
    msg['From'] = EMAIL_ADDRESS
    msg['To'] = recipient_email
    msg.set_content(BODY.format(name=recipient_name))

    # Send email
    try:
        context = ssl.create_default_context()
        with smtplib.SMTP_SSL('smtp.gmail.com', 465, context=context) as server:
            server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            server.send_message(msg)
            print(f"Email sent to {recipient_name} ({recipient_email})")
    except Exception as e:
        print(f"Failed to send email to {recipient_name} ({recipient_email}): {e}")
