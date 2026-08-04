from .models import Application


class ApplicationService:

    @staticmethod
    def update_status(application, status):
        valid_statuses = [
            choice[0]
            for choice in Application.Status.choices
        ]

        if status not in valid_statuses:
            raise ValueError(
                "Invalid application status."
            )

        application.status = status
        application.save(update_fields=["status", "updated_at"])

        return application

    @staticmethod
    def withdraw(application):
        if application.status in [
            Application.Status.HIRED,
            Application.Status.REJECTED,
        ]:
            raise ValueError(
                "This application can no longer be withdrawn."
            )

        application.status = Application.Status.WITHDRAWN
        application.save(update_fields=["status", "updated_at"])

        return application
