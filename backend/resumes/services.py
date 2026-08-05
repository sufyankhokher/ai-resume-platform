from django.db import transaction
from django.db.models import ProtectedError
from django.core.exceptions import ObjectDoesNotExist
from rest_framework.exceptions import ValidationError, PermissionDenied, NotFound

from .constants import MAX_RESUMES_PER_CANDIDATE
from .models import Resume


class ResumeService:

    @staticmethod
    def create_resume(candidate, file, validated_data):
        existing_count = Resume.objects.filter(candidate=candidate).count()
        if existing_count >= MAX_RESUMES_PER_CANDIDATE:
            raise ValidationError(
                f"You can only have up to {MAX_RESUMES_PER_CANDIDATE} resumes."
            )

        is_first_resume = existing_count == 0

        resume = Resume(
            candidate=candidate,
            file=file,
            file_size=file.size,
            is_default=is_first_resume,
            **validated_data,
        )
        resume.full_clean()
        resume.save()

        return resume

    @staticmethod
    @transaction.atomic
    def set_default_resume(candidate, resume_id):
        resume = ResumeService._get_owned_resume(candidate, resume_id)

        if resume.is_default:
            return resume

        Resume.objects.select_for_update().filter(
            candidate=candidate, is_default=True
        ).update(is_default=False)

        resume.is_default = True
        resume.save(update_fields=["is_default"])

        return resume

    @staticmethod
    @transaction.atomic
    def delete_resume(candidate, resume_id):
        resume = ResumeService._get_owned_resume(candidate, resume_id)
        was_default = resume.is_default

        try:
            resume.delete()
        except ProtectedError:
            raise ValidationError(
                "This resume is referenced by an application and cannot be deleted."
            )

        if was_default:
            next_resume = (
                Resume.objects.filter(candidate=candidate)
                .order_by("-uploaded_at")
                .first()
            )
            if next_resume:
                next_resume.is_default = True
                next_resume.save(update_fields=["is_default"])

        return None

    @staticmethod
    def _get_owned_resume(candidate, resume_id):
        try:
            resume = Resume.objects.get(id=resume_id)
        except ObjectDoesNotExist:
            raise NotFound("Resume not found.")

        if resume.candidate_id != candidate.id: #type:ignore
            raise PermissionDenied("This resume does not belong to you.")

        return resume