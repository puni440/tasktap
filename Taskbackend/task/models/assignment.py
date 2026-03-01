import uuid
from django.db import models
from accounts.models import User
from .task import Task


class TaskAssignment(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    task = models.OneToOneField(
        Task,
        on_delete=models.CASCADE,
        related_name="assignment"
    )

    worker = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="task_assignments"
    )

    assigned_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="assigned_tasks_by_me"
    )

    assigned_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.task} → {self.worker}"
