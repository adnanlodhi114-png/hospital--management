from .models import Notification


def create_notification(
    recipient,
    title,
    message,
    notification_type=Notification.NotificationType.SYSTEM,
    link="",
):
    return Notification.objects.create(
        recipient=recipient,
        title=title,
        message=message,
        notification_type=notification_type,
        link=link,
    )
from django.core.mail import send_mail
from django.conf import settings
import logging
log=logging.getLogger(__name__)

def send_email_notification(recipient,title,message):
    n=create_notification(recipient,title,message)
    if recipient.email:
        send_mail(title,message,settings.DEFAULT_FROM_EMAIL,[recipient.email],fail_silently=True)
    return n

def send_whatsapp_notification(recipient,phone,title,message):
    # Sandbox: Meta WhatsApp Cloud API / Twilio credentials .env se aayenge
    log.info("WhatsApp to %s: %s - %s",phone,title,message)
    print(f"[WhatsApp sandbox] to={phone} title={title}")
    return create_notification(recipient,title,f"WhatsApp: {message}")
