from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters, status, viewsets
from rest_framework.decorators import action
from rest_framework.exceptions import ValidationError
from rest_framework.response import Response

from applications.serializers import ApplicationSerializer
from applications.models import Application

from .models import Job
from .permissions import IsJobOwner, IsRecruiterOrReadOnly
from .serializers import JobSerializer
from .services import JobService


class JobViewSet(viewsets.ModelViewSet):
    serializer_class = JobSerializer

    def get_permissions(self):
        if self.action == "apply":
            return []

        if self.action in [
            "list",
            "retrieve",
        ]:
            return []

        return [
            IsRecruiterOrReadOnly(),
            IsJobOwner(),
    ]

    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter,
    ]

    filterset_fields = [
        "employment_type",
        "experience_level",
        "workplace_type",
        "status",
    ]

    search_fields = [
        "title",
        "description",
        "location",
    ]

    ordering_fields = [
        "created_at",
        "salary_min",
        "salary_max",
        "application_deadline",
    ]

    ordering = [
        "-created_at",
    ]

    def get_queryset(self):    #type:ignore
        queryset = Job.objects.select_related(
            "company",
            "created_by",
        )

        user = self.request.user

        if (
            user.is_authenticated
            and user.role == user.Role.RECRUITER    #type:ignore
        ):
            return queryset.filter(created_by=user)

        return queryset.filter(status=Job.Status.PUBLISHED)

    def perform_create(self, serializer):
        try:
            JobService.create_job(
                self.request.user,
                serializer,
            )
        except ValueError as e:
            raise ValidationError(str(e))

    @action(detail=True, methods=["post"])
    def publish(self, request, pk=None):
        job = self.get_object()

        try:
            JobService.publish_job(job)
        except ValueError as e:
            raise ValidationError(str(e))

        return Response(
            {
                "detail": "Job published successfully."
            },
            status=status.HTTP_200_OK,
        )

    @action(detail=True, methods=["post"])
    def apply(self, request, pk=None):
        if not request.user.is_authenticated:
            return Response(
                {
                    "detail": "Authentication credentials were not provided."
                },  
                status=status.HTTP_401_UNAUTHORIZED,
            )

        job = self.get_object()

        try:
            application = JobService.apply_to_job(
                request.user,
                job,
            )
        except ValueError as e:
            raise ValidationError(str(e))

        serializer = ApplicationSerializer(application)

        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED,
        )
    @action(detail=True, methods=["get"])
    def applications(self, request, pk=None):
        job = self.get_object()

        if job.created_by != request.user:
            raise ValidationError(
                "You do not have permission to view these applications."
            )

        applications = job.applications.select_related(
            "candidate"
        )

        serializer = ApplicationSerializer(
            applications,
            many=True,
        )

        return Response(serializer.data)