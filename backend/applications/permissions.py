from rest_framework.permissions import SAFE_METHODS, BasePermission


class IsApplicationOwner(BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return (
                obj.candidate == request.user
                or obj.job.created_by == request.user
            )

        return obj.job.created_by == request.user