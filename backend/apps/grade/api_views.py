from .models import Assessment, Grade
from .serializers import AssessmentSerializer, GradeSerializer
from rest_framework import viewsets
from apps.accounts.permissions import IsAdminOrSecretary


class AssessmentViewSet(viewsets.ModelViewSet):
    queryset = Assessment.objects.all()
    serializer_class = AssessmentSerializer
    permission_classes = [IsAdminOrSecretary]


class GradeViewSet(viewsets.ModelViewSet):
    queryset = Grade.objects.all()
    serializer_class = GradeSerializer
    permission_classes = [IsAdminOrSecretary]
