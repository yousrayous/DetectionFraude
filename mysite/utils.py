from django.core.mail import send_mail
from django.conf import settings
def send_mail_to_client():
    subject = "this email is from django server"
    message = "it's a test message from serve email"
    from_email = settings.EMAIL_HOST_USER
    recipient_list = ["yousranajjat@gmail.com"]
    send_mail(subject , message , from_email , recipient_list)