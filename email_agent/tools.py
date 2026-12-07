from email.message import EmailMessage
import smtplib
import ssl
from dotenv import load_dotenv
import os
from langchain.tools import tool

load_dotenv(override=True)

sender = os.getenv('app_mail')
password = os.getenv('app_password')

@tool
def send_email(to, subject, body):
    """
    Send an email to a recipient.

    Args:
        to: Recipient's email address.
        subject: Subject of the email.
        body: Main content of the email.
    """

    msg = EmailMessage()
    msg["Subject"] = subject
    msg["From"] = sender
    msg["To"] = to
    msg.set_content(body)

    context = ssl.create_default_context()
    with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as server:
        server.login(sender, password)
        server.send_message(msg)

    return "Email Sent Successfully"


all_tools = [send_email]