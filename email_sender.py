import smtplib

from email.mime.text import MIMEText

from config import EMAIL, PASSWORD


def send_email(domain, receiver_email):

    subject = "Domain Available Now"

    body = f"""
You can purchase now.

The domain is now available:

{domain}
"""

    msg = MIMEText(body)

    msg["Subject"] = subject
    msg["From"] = EMAIL
    msg["To"] = receiver_email

    server = smtplib.SMTP("smtp.gmail.com", 587)

    server.starttls()

    server.login(EMAIL, PASSWORD)

    server.send_message(msg)

    server.quit()