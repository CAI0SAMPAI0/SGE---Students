from rest_framework import viewsets
from apps.accounts.permissions import IsAdminOrSecretary
from .models import Student
from .serializers import StudentSerializer


class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    permission_classes = [IsAdminOrSecretary]

    filterset_fields = ["is_active"]
    search_fields = ["full_name", "registration_number", "email"]
    ordering_fields = ["full_name", "enrollment_date", "created_at"]
    ordering = ["full_name"]
