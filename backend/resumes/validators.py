from django.core.exceptions import ValidationError

from .constants import MAX_RESUME_SIZE_BYTES, MAX_RESUME_SIZE_MB


def validate_file_size(file):
    if file.size > MAX_RESUME_SIZE_BYTES:
        raise ValidationError(f"File size cannot exceed {MAX_RESUME_SIZE_MB} MB.")