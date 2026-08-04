from rest_framework import serializers

from .models import Company


class CompanySerializer(serializers.ModelSerializer):
    owner = serializers.ReadOnlyField(source="owner.email")

    class Meta:
        model = Company
        fields = [
            "id",
            "owner",
            "name",
            "slug",
            "website",
            "industry",
            "company_size",
            "description",
            "location",
            "logo",
            "is_verified",
            "created_at",
            "updated_at",
        ]

        read_only_fields = [
            "id",
            "owner",
            "slug",
            "is_verified",
            "created_at",
            "updated_at",
        ]

    def validate(self, attrs):
        user = self.context["request"].user

        if self.instance is None and Company.objects.filter(owner=user).exists():
            raise serializers.ValidationError(
                "You already own a company."
            )

        return attrs
