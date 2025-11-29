from rest_framework import serializers
from accounts.serializers import UserSerializer
from projects.serializers import ProjectSerializer
from .models import Task


class TaskSerializer(serializers.ModelSerializer):
    assigned_to = UserSerializer(read_only=True)
    project = ProjectSerializer(read_only=True)

    class Meta:
        model = Task
        fields = [
            "id", "title", "description",
            "project", "assigned_to",
            "status", "priority",
            "deadline", "created_at"
        ]


class TaskCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = [
            "title", "description",
            "project", "assigned_to",
            "status", "priority",
            "deadline"
        ]
