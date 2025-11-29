from django.urls import path
from .views import CommentListCreateView

urlpatterns = [
    path("<int:task_id>/", CommentListCreateView.as_view()),
]
