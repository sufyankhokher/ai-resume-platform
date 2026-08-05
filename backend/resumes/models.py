from django.conf import settings
from django.core.exceptions import ValidationError
from django.core.validators import FileExtensionValidator
from django.db import models

from .constants import ALLOWED_EXTENSIONS
from .validators import validate_file_size

def validate_file_size(file):
    max_size_mb = 5
    if file.size > max_size_mb * 1024 * 1024:
        raise ValidationError(f"File size cannot exceed {max_size_mb} MB.")


class Resume(models.Model):
    candidate = models.ForeignKey(
    settings.AUTH_USER_MODEL,
    on_delete=models.CASCADE,
    related_name="resumes",
    )   
    title = models.CharField(max_length=255)
    file = models.FileField(
        upload_to="resumes/%Y/%m/",
        validators=[
            validate_file_size,
            FileExtensionValidator(allowed_extensions=list(ALLOWED_EXTENSIONS)),
        ],
    )
    file_size = models.PositiveIntegerField(editable=False, null=True, blank=True)
    is_parsed = models.BooleanField(default=False)
    uploaded_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_default = models.BooleanField(default=False)

    class Meta:
        ordering = ["-uploaded_at"]

    def __str__(self):
        return f"{self.title} - {self.candidate.email}"

    def save(self, *args, **kwargs):
        if self.file:
            self.file_size = self.file.size
        super().save(*args, **kwargs)