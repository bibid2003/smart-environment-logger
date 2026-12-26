import os
import smtplib
import time
from email.message import EmailMessage

# Credentials come from environment variables, never from the code:
#   export ALERT_SENDER_EMAIL="you@gmail.com"
#   export ALERT_APP_PASSWORD="your Gmail app password"
#   export ALERT_RECEIVER_EMAIL="recipient@example.com"   # optional, defaults to the sender
SENDER_EMAIL = os.environ.get("ALERT_SENDER_EMAIL")
APP_PASSWORD = os.environ.get("ALERT_APP_PASSWORD")
RECEIVER_EMAIL = os.environ.get("ALERT_RECEIVER_EMAIL", SENDER_EMAIL)
COOLDOWN_SECONDS = 300

last_alert_time = 0


def send_email_alert(subject, body):
    global last_alert_time
    current_time = time.time()

    if not SENDER_EMAIL or not APP_PASSWORD:
        print("Email alerts disabled: set ALERT_SENDER_EMAIL and ALERT_APP_PASSWORD.")
        return

    if current_time - last_alert_time < COOLDOWN_SECONDS:
        print("Cooldown active. No alert sent.")
        return

    msg = EmailMessage()
    msg.set_content(body)
    msg["Subject"] = subject
    msg["From"] = SENDER_EMAIL
    msg["To"] = RECEIVER_EMAIL

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
            smtp.login(SENDER_EMAIL, APP_PASSWORD)
            smtp.send_message(msg)
        print("Email alert sent!")
        last_alert_time = current_time
    except Exception as e:
        print("Failed to send email:", e)
