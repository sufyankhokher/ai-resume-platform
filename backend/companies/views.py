from rest_framework import viewsets

from .models import Company
from .permissions import IsCompanyOwner, IsRecruiterOrReadOnly
from .serializers import CompanySerializer


from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters, viewsets

from .models import Company
from .permissions import IsCompanyOwner, IsRecruiterOrReadOnly
from .serializers import CompanySerializer


class CompanyViewSet(viewsets.ModelViewSet):
    serializer_class = CompanySerializer
    permission_classes = [
        IsRecruiterOrReadOnly,
        IsCompanyOwner,
    ]

    queryset = Company.objects.select_related("owner")

    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter,
    ]

    filterset_fields = [
        "industry",
        "company_size",
        "is_verified",
    ]

    search_fields = [
        "name",
        "industry",
        "headquarters",
    ]

    ordering_fields = [
        "name",
        "created_at",
        "founded_year",
    ]

    ordering = ["name"]

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)
