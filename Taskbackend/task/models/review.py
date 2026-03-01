import uuid
from django.db import models
from accounts.models import User
from .task import Task


class TaskReview(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    task = models.ForeignKey(Task, on_delete=models.CASCADE, related_name="reviews")

    reviewer = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="reviews_given"
    )

    reviewee = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="reviews_received"
    )

    rating = models.PositiveSmallIntegerField()  # 1–5
    comment = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("task", "reviewer")

    def __str__(self):
        return f"{self.task} | {self.rating}"
