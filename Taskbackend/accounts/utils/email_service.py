from django.core.mail import send_mail
from django.conf import settings

def send_email_otp(email, otp):
    subject = "Your Email Verification Code"
    message = f"Your email verification code is: {otp}\nValid for 10 minutes."
    send_mail(subject, message, settings.EMAIL_HOST_USER, [email])
