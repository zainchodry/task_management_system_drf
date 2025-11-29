from rest_framework.permissions import BasePermission


class IsTeamOwner(BasePermission):
    """
    Only team owner can update / delete team
    """

    def has_object_permission(self, request, view, obj):
        return obj.owner == request.user
