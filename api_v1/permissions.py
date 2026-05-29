from rest_framework import permissions


class AllowAnyPermission(permissions.BasePermission):
    def has_permission(self, request, view):
        return True
