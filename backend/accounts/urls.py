from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView

from .views import (
    CandidateRegistrationView,
    LoginView,
    LogoutView,
    MeView,
    RecruiterRegistrationView,
)

urlpatterns = [
    path("login/", LoginView.as_view(), name="login"),
    path("refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("logout/", LogoutView.as_view(), name="logout"),
    path("me/", MeView.as_view(), name="me"),
    path(
        "register/candidate/",
        CandidateRegistrationView.as_view(),
        name="candidate-register",
    ),
    path(
        "register/recruiter/",
        RecruiterRegistrationView.as_view(),
        name="recruiter-register",
    ),
]