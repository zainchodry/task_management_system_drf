from django.urls import path
from .views import (
    ProjectListCreateView,
    ProjectDetailView,
    AddProjectMemberView
)

urlpatterns = [
    path("", ProjectListCreateView.as_view()),
    path("<int:pk>/", ProjectDetailView.as_view()),
    path("<int:pk>/add-member/", AddProjectMemberView.as_view()),
]
