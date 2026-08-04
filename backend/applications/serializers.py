from rest_framework import serializers

from .models import Application


class ApplicationSerializer(serializers.ModelSerializer):
    candidate = serializers.ReadOnlyField(source="candidate.email")
    job = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Application
        fields = [
            "id",
            "candidate",
            "job",
            "status",
            "cover_letter",
            "applied_at",
            "updated_at",
        ]

        read_only_fields = [
            "id",
            "candidate",
            "job",
            "applied_at",
            "updated_at",
        ]