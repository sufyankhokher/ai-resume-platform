from rest_framework import serializers

from .models import Job


class JobSerializer(serializers.ModelSerializer):
    company = serializers.StringRelatedField(read_only=True)
    created_by = serializers.ReadOnlyField(source="created_by.email")

    class Meta:
        model = Job
        fields = [
            "id",
            "company",
            "created_by",
            "title",
            "slug",
            "description",
            "employment_type",
            "experience_level",
            "workplace_type",
            "salary_min",
            "salary_max",
            "currency",
            "location",
            "skills",
            "application_deadline",
            "status",
            "created_at",
            "updated_at",
        ]

        read_only_fields = [
            "id",
            "company",
            "created_by",
            "slug",
            "created_at",
            "updated_at",
        ]