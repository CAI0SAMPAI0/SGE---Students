from rest_framework import viewsets
from apps.accounts.permissions import IsAdminOrSecretary
from .models import Teacher
from .serializers import TeacherSerializer


class TeacherViewSet(viewsets.ModelViewSet):
    queryset = Teacher.objects.all()
    serializer_class = TeacherSerializer
    permission_classes = [IsAdminOrSecretary]
