from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status

from task.models import Task, TaskApplication
from accounts.models import UserRole, Role


class ApplyTaskView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, task_id):
        user = request.user

        # Check WORKER role
        if not UserRole.objects.filter(
            user=user,
            role__name="WORKER"
        ).exists():
            return Response(
                {"error": "Only WORKERS can apply."},
                status=status.HTTP_403_FORBIDDEN
            )

        # Get task
        try:
            task = Task.objects.get(id=task_id)
        except Task.DoesNotExist:
            return Response(
                {"error": "Task not found."},
                status=status.HTTP_404_NOT_FOUND
            )

        # Task must be OPEN
        if task.status != "OPEN":
            return Response(
                {"error": "Task is not open for applications."},
                status=status.HTTP_400_BAD_REQUEST
            )

        # Cannot apply to own task
        if task.created_by == user:
            return Response(
                {"error": "You cannot apply to your own task."},
                status=status.HTTP_400_BAD_REQUEST
            )

        # Prevent duplicate application
        if TaskApplication.objects.filter(task=task, worker=user).exists():
            return Response(
                {"error": "You already applied to this task."},
                status=status.HTTP_400_BAD_REQUEST
            )

        # Create application
        application = TaskApplication.objects.create(
            task=task,
            worker=user,
            cover_message=request.data.get("cover_message", ""),
            expected_price=request.data.get("expected_price")
        )

        return Response(
            {"message": "Application submitted successfully."},
            status=status.HTTP_201_CREATED
        )
