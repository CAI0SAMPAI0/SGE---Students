from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Teacher
from .serializers import TeacherSerializer
from rest_framework import status
from django.shortcuts import get_object_or_404
from rest_framework import viewsets
from apps.accounts.permissions import IsAdminOrSecretary


class TeacherViewSet(viewsets.ModelViewSet):
    queryset = Teacher.objects.all()
    serializer_class = TeacherSerializer
    permission_classes = [IsAdminOrSecretary]
