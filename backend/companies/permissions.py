from rest_framework.permissions import SAFE_METHODS, BasePermission

from accounts.models import User


class IsRecruiterOrReadOnly(BasePermission):
    """
    Anyone can read.
    Only recruiters can create companies.
    """

    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True

        return (
            request.user.is_authenticated
            and request.user.role == User.Role.RECRUITER
        )


class IsCompanyOwner(BasePermission):
    """
    Only the owner of the company can update or delete it.
    """

    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True

        return obj.owner == request.user
