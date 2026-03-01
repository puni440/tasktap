from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import timedelta
from accounts.models import User


class Command(BaseCommand):
    help = "Delete users who didn't verify phone in 24 hours"

    def handle(self, *args, **kwargs):
        limit_time = timezone.now() - timedelta(hours=24)
        qs = User.objects.filter(
            is_phone_verified=False,
            date_joined__lt=limit_time,
        )
        count = qs.count()
        qs.delete()
        self.stdout.write(f"Deleted {count} unverified users")
