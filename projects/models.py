from django.db import models
from django.conf import settings


class Project(models.Model):
    """
    Each project belongs to an owner
    and can have multiple members.
    """
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="owned_projects"
    )
    members = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        related_name="project_memberships",
        blank=True
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
