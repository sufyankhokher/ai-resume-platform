from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import ResumeViewSet

router = DefaultRouter()
router.register("",ResumeViewSet,basename="resumes")

urlpatterns = [
    path("", include(router.urls))
]
