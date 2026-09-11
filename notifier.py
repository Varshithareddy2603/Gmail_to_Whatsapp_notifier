"""import imaplib
import email
from email.header import decode_header
from twilio.rest import Client
import time

# =============== CONFIG ===============
EMAIL = "varshithareddym26@gmail.com"
APP_PASSWORD = "qeubmsmzbirsmsli"
IMAP_SERVER = "imap.gmail.com"
IMAP_PORT = 993

TWILIO_SID = "AC94a9fbae4dc1dfe2951b2989ca719753"
TWILIO_AUTH_TOKEN = "a00f62ff5c2e1fe2a4ea5f27de4c4428"
FROM_WHATSAPP = "whatsapp:+14155238886"       # Twilio sandbox number
TO_WHATSAPP = "whatsapp:+917569581081"        # Your WhatsApp number

KEYWORDS = ["urgent", "interview", "offer","important", "recruiter", "job", "application", "resume", "hiring", "vacancy", "position", "opportunity", "candidate", "selection", "shortlist", "interview schedule", "job alert", "job notification",]
IMPORTANT_SENDERS = ["recruiter@example.com"]
# ======================================

def send_whatsapp_message(body):
    client = Client(TWILIO_SID, TWILIO_AUTH_TOKEN)
    message = client.messages.create(
        body=body,
        from_=FROM_WHATSAPP,
        to=TO_WHATSAPP
    )
    print("✅ WhatsApp message sent:", message.sid)

def check_email():
    mail = imaplib.IMAP4_SSL(IMAP_SERVER, IMAP_PORT)
    mail.login(EMAIL, APP_PASSWORD)
    mail.select("inbox")

    status, messages = mail.search(None, 'UNSEEN')  # Unread emails
    email_ids = messages[0].split()

    for eid in email_ids:
        _, msg_data = mail.fetch(eid, "(RFC822)")
        for response_part in msg_data:
            if isinstance(response_part, tuple):
                msg = email.message_from_bytes(response_part[1])
                subject = decode_header(msg["Subject"])[0][0]
                if isinstance(subject, bytes):
                    subject = subject.decode()
                sender = msg.get("From")

                # Check for importance
                if any(word.lower() in subject.lower() for word in KEYWORDS) or any(s in sender for s in IMPORTANT_SENDERS):
                    body = f"📩 New Important Email:\nFrom: {sender}\nSubject: {subject}"
                    send_whatsapp_message(body)

    mail.logout()

# Check every 60 seconds
while True:
    print("🔄 Checking for important emails...")
    # ✅ Only run if directly called, not imported
    check_email()
    time.sleep(60)

"""
# notifier.py

import imaplib
import email
from email.header import decode_header
from twilio.rest import Client

# === CONFIG ===
TWILIO_SID = 'AC94a9fbae4dc1dfe2951b2989ca719753'           # Replace with your Twilio SID
TWILIO_AUTH_TOKEN = 'a00f62ff5c2e1fe2a4ea5f27de4c4428'     # Replace with your Twilio Auth Token
FROM_WA = 'whatsapp:+14155238886'         # Twilio sandbox WhatsApp number
TO_WA = 'whatsapp:+917569581081'          # Your verified WhatsApp number

EMAIL_USER = 'varshithareddym26@gmail.com'       # Your Gmail
EMAIL_PASS = 'qeubmsmzbirsmsli'          # App password (not your Gmail password)

client = Client(TWILIO_SID, TWILIO_AUTH_TOKEN)
mail = None

def login_email():
    """Login to Gmail via IMAP"""
    global mail
    mail = imaplib.IMAP4_SSL("imap.gmail.com")
    mail.login(EMAIL_USER, EMAIL_PASS)

def fetch_latest_email():
    """Fetch the latest unread email subject"""
    mail.select("inbox")
    result, data = mail.search(None, 'UNSEEN')
    email_ids = data[0].split()

    if not email_ids:
        return None  # No new email

    latest_id = email_ids[-1]
    result, data = mail.fetch(latest_id, "(RFC822)")
    raw_email = data[0][1]
    msg = email.message_from_bytes(raw_email)

    # Decode email subject
    subject = decode_header(msg["subject"])[0][0]
    if isinstance(subject, bytes):
        subject = subject.decode(errors="ignore")

    return subject

def send_whatsapp_message(body):
    """Send a message via WhatsApp using Twilio API"""
    try:
        message = client.messages.create(
            body=body,
            from_=FROM_WA,
            to=TO_WA
        )
        return f"✅ WhatsApp message sent: {message.sid}"
    except Exception as e:
        return f"❌ WhatsApp send failed: {e}"

# Do not auto-run anything on import!
if __name__ == "__main__":
    print("⚠️ Run 'app_gui.py' to use the GUI.")

