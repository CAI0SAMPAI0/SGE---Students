from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Student
from .serializers import StudentSerializer
from rest_framework import status
from django.shortcuts import get_object_or_404
from rest_framework import viewsets
from apps.accounts.permissions import IsAdminOrSecretary


class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    permission_classes = [IsAdminOrSecretary]

    filterset_fields = ["is_active"]
    search_fields = ["full_name", "registration_number", "email"]
    ordering_fields = ["full_name", "enrollment_date", "created_at"]
    ordering = ["full_name"]


class StudentListCreateAPIView(APIView):
    def get(self, request):
        alunos = Student.objects.all()
        serializer = StudentSerializer(alunos, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = StudentSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class StudentDetailAPIView(APIView):
    def get_object(self, pk):
        return get_object_or_404(Student, pk=pk)

    def get(self, request, pk):
        aluno = self.get_object(pk)
        serializer = StudentSerializer(aluno)
        return Response(serializer.data)

    def put(self, request, pk):
        aluno = self.get_object(pk)
        serializer = StudentSerializer(aluno, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def patch(self, request, pk):
        aluno = self.get_object(pk)
        serializer = StudentSerializer(aluno, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def delete(self, request, pk):
        student = self.get_object(pk)
        student.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
