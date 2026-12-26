from rest_framework import serializers
from .models import Teacher


class TeacherSerializer(serializers.ModelSerializer):
    class Meta:
        model = Teacher
        fields = [
            "id",
            "registration_number",
            "full_name",
            "email",
            "admission_date",
            "specialties",
            "is_active",
        ]
        read_only_fields = ["id", "registration_number"]
