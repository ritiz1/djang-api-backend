# api/permissions.py

from rest_framework import permissions

class IsOwnerOrReadOnly(permissions.BasePermission):
    """
    Custom permission to only allow owners of an object to edit it.
    """
    def has_object_permission(self, request, view, obj):
        # 1. READ permissions are allowed to any request (GET, HEAD, OPTIONS).
        if request.method in permissions.SAFE_METHODS:
            return True

        # 2. WRITE permissions (PUT, PATCH, DELETE) are only allowed to the owner.
        # Check if the Item's user ID matches the logged-in user's ID.
        return obj.user == request.user