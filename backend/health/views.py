from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status


class HealthCheckAPIView(APIView):

    def get(self, request):
        return Response(
            {
                "status": "healthy",
                "application": "AI Resume Intelligence Platform",
                "version": "1.0.0",
            },
            status=status.HTTP_200_OK,
        )