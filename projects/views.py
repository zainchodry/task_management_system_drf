from rest_framework import generics, permissions
from rest_framework.response import Response
from django.contrib.auth import get_user_model
from .models import Project
from .serializers import (
    ProjectSerializer,
    ProjectCreateSerializer,
    AddMemberSerializer
)
from django.db import models

User = get_user_model()


class ProjectListCreateView(generics.ListCreateAPIView):
    """
    GET -> list user projects
    POST -> create project
    """
    permission_classes = [permissions.IsAuthenticated]
    queryset = Project.objects.all()

    def get_queryset(self):
        user = self.request.user
        return Project.objects.filter(
            models.Q(owner=user) | models.Q(members=user)
        ).distinct()

    def get_serializer_class(self):
        if self.request.method == "POST":
            return ProjectCreateSerializer
        return ProjectSerializer

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


class ProjectDetailView(generics.RetrieveUpdateDestroyAPIView):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = ProjectSerializer
    queryset = Project.objects.all()


class AddProjectMemberView(generics.GenericAPIView):
    """
    Add a member to project
    """
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = AddMemberSerializer

    def post(self, request, pk):
        project = Project.objects.get(pk=pk)

        if project.owner != request.user:
            return Response({"error": "Only owner can add members"}, status=403)

        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        user = User.objects.get(id=serializer.validated_data["user_id"])
        project.members.add(user)
    
        return Response({"message": "Member added successfully"})
