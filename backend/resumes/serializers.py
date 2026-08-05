from rest_framework import serializers

from .models import Resume

class ResumeSerializer(serializers.ModelSerializer):

    class Meta:
        model = Resume
        fields = [
            'id',
            'candidate',
            'title',
            'file',
            'file_size',
            'is_default',
            'is_parsed',
            'uploaded_at',
            'updated_at'
        ]
        read_only_fields = [
            "id",
            "candidate",
            "file_size",
            "is_default",
            "is_parsed",
            "uploaded_at",
            "updated_at",
        ]