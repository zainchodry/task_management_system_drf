from django.contrib.auth import get_user_model
from rest_framework import generics, permissions
from rest_framework.response import Response
from .models import Team, TeamMember
from .serializers import (
    TeamSerializer,
    TeamCreateSerializer,
    AddMemberSerializer,
    TeamMemberSerializer,
)
from .permissions import IsTeamOwner

User = get_user_model()


class TeamListCreateView(generics.ListCreateAPIView):
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        return Team.objects.filter(owner=user) | Team.objects.filter(
            members__user=user
        )

    def get_serializer_class(self):
        if self.request.method == "POST":
            return TeamCreateSerializer
        return TeamSerializer

    def perform_create(self, serializer):
        team = serializer.save(owner=self.request.user)
        TeamMember.objects.create(team=team, user=self.request.user, role="admin")


class TeamDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Team.objects.all()
    permission_classes = [permissions.IsAuthenticated, IsTeamOwner]

    def get_serializer_class(self):
        if self.request.method in ["PUT", "PATCH"]:
            return TeamCreateSerializer
        return TeamSerializer


class AddMemberView(generics.GenericAPIView):
    serializer_class = AddMemberSerializer
    permission_classes = [permissions.IsAuthenticated, IsTeamOwner]
    queryset = Team.objects.all()

    def post(self, request, pk):
        team = self.get_object()

        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        user = User.objects.get(id=serializer.validated_data["user_id"])
        role = serializer.validated_data["role"]

        # Prevent duplicates
        if TeamMember.objects.filter(team=team, user=user).exists():
            return Response({"error": "User already in team"}, status=400)

        TeamMember.objects.create(team=team, user=user, role=role)

        return Response({"message": "Member added successfully"})


class TeamMembersListView(generics.ListAPIView):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = TeamMemberSerializer

    def get_queryset(self):
        team_id = self.kwargs["pk"]
        return TeamMember.objects.filter(team_id=team_id)
