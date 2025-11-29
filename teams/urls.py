from django.urls import path
from .views import (
    TeamListCreateView,
    TeamDetailView,
    AddMemberView,
    TeamMembersListView,
)

urlpatterns = [
    path("", TeamListCreateView.as_view()),                      # GET, POST
    path("<int:pk>/", TeamDetailView.as_view()),                 # GET, PUT, PATCH, DELETE
    path("<int:pk>/members/", TeamMembersListView.as_view()),    # GET
    path("<int:pk>/add-member/", AddMemberView.as_view()),       # POST
]
