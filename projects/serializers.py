from rest_framework import serializers
from accounts.serializers import UserSerializer
from .models import Project


class ProjectSerializer(serializers.ModelSerializer):
    owner = UserSerializer(read_only=True)
    members = UserSerializer(read_only=True, many=True)

    class Meta:
        model = Project
        fields = [
            "id", "name", "description",
            "owner", "members",
            "created_at"
        ]


class ProjectCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = ["name", "description"]


class AddMemberSerializer(serializers.Serializer):
    user_id = serializers.IntegerField()
