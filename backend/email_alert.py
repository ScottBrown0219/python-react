import smtplib
from email.message import EmailMessage
from config import EMAIL_SETTINGS

async def send_alert_email(subject, body):
    msg = EmailMessage()
    msg.set_content(body)
    msg["Subject"] = subject
    msg["From"] = EMAIL_SETTINGS['user']
    msg["To"] = EMAIL_SETTINGS['alert_recipient']

    try:
        with smtplib.SMTP(EMAIL_SETTINGS['host'], EMAIL_SETTINGS['port']) as server:
            server.starttls()
            server.login(EMAIL_SETTINGS['user'], EMAIL_SETTINGS['password'])
            server.send_message(msg)
            print("Alert email sent.")
    except Exception as e:
        print("Failed to send email:", e)