from django.core.cache import cache
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Classroom, Enrollment
from .serializers import ClassroomSerializer, EnrollmentSerializer
from rest_framework import status
from django.shortcuts import get_object_or_404
from rest_framework import viewsets
from apps.accounts.permissions import IsAdminOrSecretary


class ClassroomViewSet(viewsets.ModelViewSet):
    queryset = Classroom.objects.all()
    serializer_class = ClassroomSerializer
    permission_classes = [IsAdminOrSecretary]

    CACHE_KEY = "classrooms_list_cache"

    def list(self, request, *args, **kwargs):
        if request.query_params:
            return super().list(request, *args, **kwargs)

        data = cache.get(self.CACHE_KEY)

        if data is None:
            response = super().list(request, *args, **kwargs)
            cache.set(self.CACHE_KEY, response.data, timeout=60 * 5)
            return response

        return Response(data)

    def perform_create(self, serializer):
        serializer.save()
        cache.delete(self.CACHE_KEY)

    def perform_update(self, serializer):
        serializer.save()
        cache.delete(self.CACHE_KEY)

    def perform_destroy(self, instance):
        instance.delete()
        cache.delete(self.CACHE_KEY)


class EnrollmentViewSet(viewsets.ModelViewSet):
    queryset = Enrollment.objects.all()
    serializer_class = EnrollmentSerializer
    permission_classes = [IsAdminOrSecretary]
