from rest_framework import serializers
from task.models.task import Task


class TaskListSerializer(serializers.ModelSerializer):
    created_by = serializers.StringRelatedField()

    class Meta:
        model = Task
        fields = (
            "id",
            "title",
            "budget_type",
            "budget_amount",
            "currency",
            "location",
            "is_remote",
            "status",
            "created_by",
            "created_at",
        )


class TaskDetailSerializer(serializers.ModelSerializer):
    created_by = serializers.StringRelatedField()
    assigned_to = serializers.StringRelatedField()

    class Meta:
        model = Task
        fields = "__all__"


class TaskCreateSerializer(serializers.ModelSerializer):

    class Meta:
        model = Task
        fields = (
            "title",
            "description",
            "budget_type",
            "budget_amount",
            "currency",
            "location",
            "is_remote",
            "start_date",
            "end_date",
            "is_urgent",
        )

    def create(self, validated_data):
        user = self.context["request"].user

        task = Task.objects.create(created_by=user, **validated_data)

        return task


class TaskUpdateSerializer(serializers.ModelSerializer):

    class Meta:
        model = Task
        fields = (
            "title",
            "description",
            "budget_amount",
            "location",
            "is_remote",
            "start_date",
            "end_date",
            "is_urgent",
        )

    def validate(self, data):
        task = self.instance
        if task.status != Task.Status.OPEN:
            raise serializers.ValidationError("Only OPEN tasks can be updated.")
        return data
