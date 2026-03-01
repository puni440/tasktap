from rest_framework.generics import CreateAPIView, ListAPIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import PermissionDenied
from rest_framework import status

from task.serializers.taskSerializers import TaskListSerializer
from task.models.task import Task
from task.serializers import TaskCreateSerializer
from accounts.models import UserRole
from rest_framework.response import Response


class CreateTaskView(CreateAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskCreateSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        user = self.request.user

        # ✅ Check POSTER role
        if not UserRole.objects.filter(user=user, role__name="POSTER").exists():
            raise PermissionDenied("Only posters can create tasks")

        serializer.save()


class TaskListView(ListAPIView):
    def get(self, request):
        queryset = Task.objects.all()
        serializer = TaskListSerializer(queryset, many=True)

        return Response({"tasks": serializer.data}, status=status.HTTP_200_OK)
