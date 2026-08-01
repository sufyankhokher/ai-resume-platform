from rest_framework.permissions import BasePermission

from .models import User


class IsAdmin(BasePermission):

    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and request.user.role == User.Role.ADMIN
        )


class IsRecruiter(BasePermission):

    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and request.user.role == User.Role.RECRUITER
        )


class IsCandidate(BasePermission):

    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and request.user.role == User.Role.CANDIDATE
        )


class IsVerifiedRecruiter(BasePermission):

    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and request.user.role == User.Role.RECRUITER
            and request.user.verification_status
            == User.VerificationStatus.VERIFIED
        )


class IsAdminOrRecruiter(BasePermission):

    def has_permission(self, request, view): #type:ignore
        return (
            request.user.is_authenticated
            and request.user.role
            in [User.Role.ADMIN, User.Role.RECRUITER]
        )