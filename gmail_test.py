import smtplib, ssl

EMAIL = "Zacharylflores5@gmail.com"   # your Gmail
PASSWORD = "tydjxrsujtipmrlq"         # your app password

try:
    context = ssl.create_default_context()
    with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as server:
        server.login(EMAIL, PASSWORD)
        print("✅ Login successful!")
except Exception as error:
    print("❌ Login failed:", error)
