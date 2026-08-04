from django.contrib.auth import authenticate
from rest_framework import serializers
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework_simplejwt.tokens import RefreshToken

from .models import User


class LoginSerializer(TokenObtainPairSerializer):
    email = serializers.EmailField()
    username = None

    def validate(self, attrs):
        email = attrs.get("email")
        password = attrs.get("password")

        user = authenticate(
            request=self.context.get("request"),
            email=email,
            password=password,
        )

        if user is None:
            raise serializers.ValidationError("Invalid email or password.")

        attrs["username"] = user.email

        return super().validate(attrs)


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = (
            "id",
            "email",
            "role",
            "verification_status",
            "date_joined",
        )


class CandidateRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)

    class Meta:
        model = User
        fields = (
            "email",
            "password",
        )

    def create(self, validated_data):
        return User.objects.create_user(
            email=validated_data["email"],
            password=validated_data["password"],
            role=User.Role.CANDIDATE,
            verification_status=User.VerificationStatus.VERIFIED,
        ) # type: ignore


class RecruiterRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)

    class Meta:
        model = User
        fields = (
            "email",
            "password",
        )

    def create(self, validated_data):
        return User.objects.create_user(
            email=validated_data["email"],
            password=validated_data["password"],
            role=User.Role.RECRUITER,
            verification_status=User.VerificationStatus.PENDING,
        ) # type: ignore


class LogoutSerializer(serializers.Serializer):
    refresh = serializers.CharField()

    def save(self):         #type:ignore
        token = RefreshToken(self.validated_data["refresh"]) #type:ignore
        token.blacklist()