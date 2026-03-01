import secrets
from django.utils import timezone
from datetime import timedelta
from django.contrib.auth.hashers import make_password, check_password
from accounts.models import OTP

import string
import secrets


def generate_otp():
    return f"{secrets.randbelow(1000000):06d}"  # 6-digit


def generate_email_otp(length=6):
    chars = string.ascii_uppercase + string.digits
    return "".join(secrets.choice(chars) for _ in range(length))


def create_email_otp(user, email, purpose):
    OTP.objects.filter(user=user, purpose=purpose, is_used=False).update(is_used=True)

    raw_otp = generate_email_otp(6)
    otp_hash = make_password(raw_otp)
    expires_at = timezone.now() + timedelta(minutes=10)

    OTP.objects.create(
        user=user,
        destination=email,
        otp_hash=otp_hash,
        purpose=purpose,
        expires_at=expires_at,
    )

    return raw_otp


def can_resend_otp(user, purpose, cooldown_seconds=60):
    last_otp = (
        OTP.objects.filter(user=user, purpose=purpose).order_by("-created_at").first()
    )

    if not last_otp:
        return True, 0

    diff = (timezone.now() - last_otp.created_at).total_seconds()
    if diff < cooldown_seconds:
        return False, int(cooldown_seconds - diff)

    return True, 0


def create_and_store_otp(user, destination, purpose):
    # Invalidate old OTPs for same purpose
    OTP.objects.filter(user=user, purpose=purpose, is_used=False).update(is_used=True)

    raw_otp = generate_otp()
    otp_hash = make_password(raw_otp)

    expires_at = timezone.now() + timedelta(minutes=5)

    OTP.objects.create(
        user=user,
        destination=destination,
        otp_hash=otp_hash,
        purpose=purpose,
        expires_at=expires_at,
    )

    return raw_otp


def verify_otp(user, raw_otp, purpose, max_attempts=5):
    try:
        otp_obj = OTP.objects.filter(user=user, purpose=purpose, is_used=False).latest(
            "created_at"
        )
    except OTP.DoesNotExist:
        return False, "No active OTP found"

    if otp_obj.is_expired():
        return False, "OTP expired"

    if otp_obj.attempts >= max_attempts:
        return False, "Too many wrong attempts"

    if not check_password(raw_otp, otp_obj.otp_hash):
        otp_obj.attempts += 1
        otp_obj.save()
        return False, "Invalid OTP"

    # Success
    otp_obj.is_used = True
    otp_obj.save()
    return True, "OTP verified"
