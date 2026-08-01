from django import forms
from django.contrib.auth.forms import UserCreationForm, UserChangeForm

from .models import User


class CustomUserCreationForm(UserCreationForm):
    class Meta: # type: ignore
        model = User
        fields = ("email", "role")


class CustomUserChangeForm(UserChangeForm):
    class Meta: # type: ignore
        model = User
        fields = "__all__"