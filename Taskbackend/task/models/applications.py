import uuid
from django.db import models
from accounts.models import User
from .task import Task


class TaskApplication(models.Model):

    class Status(models.TextChoices):
        APPLIED = "APPLIED", "Applied"
        ACCEPTED = "ACCEPTED", "Accepted"
        REJECTED = "REJECTED", "Rejected"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    # Relations
    task = models.ForeignKey(
        Task,
        on_delete=models.CASCADE,
        related_name="applications"
    )

    worker = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="task_applications"
    )

    # Application details
    cover_message = models.TextField(blank=True)    
    expected_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True
    )

    # Status
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.APPLIED
    )

    applied_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("task", "worker")

    def __str__(self):
        return f"{self.worker} → {self.task}"
