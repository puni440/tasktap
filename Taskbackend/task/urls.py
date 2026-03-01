from django.urls import path
from .Views.task import CreateTaskView, TaskListView
from .Views.apply import ApplyTaskView

urlpatterns = [
    path("create/", CreateTaskView.as_view(), name="create-task"),
    path("list/", TaskListView.as_view(), name="list-tasks"),
    path("<uuid:task_id>/apply/", ApplyTaskView.as_view(), name="apply-task"),
]
