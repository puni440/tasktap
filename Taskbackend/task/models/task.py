import uuid
from django.db import models
from accounts.models import User


class Task(models.Model):

    class Status(models.TextChoices):
        OPEN = "OPEN", "Open"
        ASSIGNED = "ASSIGNED", "Assigned"
        IN_PROGRESS = "IN_PROGRESS", "In Progress"
        COMPLETED = "COMPLETED", "Completed"
        CANCELLED = "CANCELLED", "Cancelled"

    class BudgetType(models.TextChoices):
        FIXED = "FIXED", "Fixed"
        HOURLY = "HOURLY", "Hourly"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    # Ownership
    created_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="created_tasks"
    )

    assigned_to = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="assigned_tasks"
    )

    # Task details
    title = models.CharField(max_length=255)
    description = models.TextField()

    # Budget
    budget_type = models.CharField(
        max_length=10,
        choices=BudgetType.choices,
        default=BudgetType.FIXED
    )
    budget_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )
    currency = models.CharField(max_length=10, default="INR")

    # Location
    location = models.CharField(max_length=255)
    is_remote = models.BooleanField(default=False)

    # Status
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.OPEN
    )

    # Timeline
    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)

    # Control
    is_urgent = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
