from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.exceptions import ValidationError
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .models import Application
from .permissions import IsApplicationOwner
from .serializers import ApplicationSerializer
from .services import ApplicationService


class ApplicationViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = ApplicationSerializer

    permission_classes = [
        IsAuthenticated,
        IsApplicationOwner,
    ]

    queryset = Application.objects.select_related(
        "candidate",
        "job",
        "job__company",
    )

    def get_queryset(self):    #type:ignore
        user = self.request.user

        if user.role == user.Role.RECRUITER: #type:ignore
            return (
                Application.objects.select_related(
                    "candidate",
                    "job",
                    "job__company",
                )
                .filter(job__created_by=user)
                .order_by("-applied_at")
            )

        return (
            Application.objects.select_related(
                "candidate",
                "job",
                "job__company",
            )
            .filter(candidate=user)
            .order_by("-applied_at")
        )

    @action(detail=False, methods=["get"])
    def my(self, request):
        serializer = self.get_serializer(
            self.get_queryset(),
            many=True,
        )

        return Response(serializer.data)

    @action(detail=True, methods=["patch"])
    def status(self, request, pk=None):
        application = self.get_object()

        if application.job.created_by != request.user:
            raise ValidationError(
                "You do not have permission."
            )

        status_value = request.data.get("status")

        try:
            ApplicationService.update_status(
                application,
                status_value,
            )
        except ValueError as e:
            raise ValidationError(str(e))

        serializer = self.get_serializer(application)

        return Response(serializer.data)

    @action(detail=True, methods=["post"])
    def withdraw(self, request, pk=None):
        application = self.get_object()

        if application.candidate != request.user:
            raise ValidationError(
                "You can only withdraw your own application."
            )

        try:
            ApplicationService.withdraw(
                application
            )
        except ValueError as e:
            raise ValidationError(str(e))

        serializer = self.get_serializer(application)

        return Response(
            serializer.data,
            status=status.HTTP_200_OK,
        )