from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .models import Resume
from .serializers import ResumeSerializer
from .services import ResumeService


class ResumeViewSet(viewsets.ModelViewSet):
    """
    Resume API.

    Supports:
    - List candidate resumes
    - Retrieve a resume
    - Upload a resume
    - Delete a resume
    - Set a resume as default

    Updating resumes is intentionally disabled.
    """

    queryset = Resume.objects.none()
    serializer_class = ResumeSerializer
    permission_classes = [IsAuthenticated]
    http_method_names = ["get", "post", "delete", "head", "options"]

    def get_queryset(self):  # type:ignore
        """Return only resumes owned by the authenticated candidate."""
        return Resume.objects.filter(candidate=self.request.user)

    def perform_create(self, serializer):
        """
        Create a resume through the service layer.
        """
        validated_data = dict(serializer.validated_data)
        file = validated_data.pop("file")

        resume = ResumeService.create_resume(
            candidate=self.request.user,
            file=file,
            validated_data=validated_data,
        )

        serializer.instance = resume

    def destroy(self, request, *args, **kwargs):
        """
        Delete a resume through the service layer.
        """
        resume = self.get_object()

        ResumeService.delete_resume(
            candidate=request.user,
            resume_id=resume.id,
        )

        return Response(status=status.HTTP_204_NO_CONTENT)

    @action(
        detail=True,
        methods=["post"],
        url_path="set-default",
    )
    def set_default(self, request, *args, **kwargs):
        """
        Make a resume the candidate's default resume.
        """
        resume = ResumeService.set_default_resume(
            candidate=request.user,
            resume_id=kwargs["pk"],
        )

        serializer = self.get_serializer(resume)

        return Response(serializer.data, status=status.HTTP_200_OK)
