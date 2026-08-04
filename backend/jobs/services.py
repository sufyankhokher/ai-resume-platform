from applications.models import Application
from companies.models import Company

from .models import Job


class JobService:

    @staticmethod
    def create_job(user, serializer):
        try:
            company = Company.objects.get(owner=user)
        except Company.DoesNotExist:
            raise ValueError(
                "You must create a company before posting a job."
            )

        serializer.save(
            company=company,
            created_by=user,
            status=Job.Status.DRAFT,
        )

    @staticmethod
    def publish_job(job):
        if not job.company.is_verified:
            raise ValueError(
                "Your company must be verified before publishing jobs."
            )

        job.status = Job.Status.PUBLISHED
        job.save()

        return job

    @staticmethod
    def apply_to_job(user, job):
        if user.role != user.Role.CANDIDATE:
            raise ValueError(
                "Only candidates can apply for jobs."
            )

        if job.status != Job.Status.PUBLISHED:
            raise ValueError(
                "This job is not accepting applications."
            )   

        if Application.objects.filter(
            candidate=user,
            job=job,
        ).exists():
            raise ValueError(
                "You have already applied for this job."
            )

        return Application.objects.create(
            candidate=user,
            job=job,
        )