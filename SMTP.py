import smtplib
import time
from dotenv import load_dotenv
import os
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

# ==========================
# Load emails from file
# ==========================
def load_emails_from_file(file_path):
    with open(file_path, 'r') as file:
        emails = [line.strip() for line in file if line.strip()]
    return emails


# ==========================
# CONFIG (SAFE VERSION)
# ==========================
load_dotenv()
your_email = os.getenv("EMAIL_USER")       # from environment variable
your_password = os.getenv("EMAIL_PASS")    # App Password (NOT real password)

smtp_server = "smtp.gmail.com"
port = 587


# ==========================
# Email list file
# ==========================
file_path = "emails.txt"
recipients = load_emails_from_file(file_path)


# ==========================
# Email content
# ==========================
subject = "the subject of the email"

body = """
the body of the email
"""


# ==========================
# SMTP connection
# ==========================
try:
    with smtplib.SMTP(smtp_server, port) as server:
        server.starttls()
        server.login(your_email, your_password)

        for i, recipient in enumerate(recipients, start=1):

            msg = MIMEMultipart()
            msg["From"] = your_email
            msg["To"] = recipient
            msg["Subject"] = subject

            msg.attach(MIMEText(body, "plain"))

            server.sendmail(your_email, recipient, msg.as_string())

            print(f"[{i}/{len(recipients)}] Sent to: {recipient}")

            # small delay to avoid spam detection
            time.sleep(2)

    print("\n All emails sent successfully!")

except Exception as e:
    print(" Error:", e)