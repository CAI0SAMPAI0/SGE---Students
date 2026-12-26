from rest_framework import serializers
from .models import Student


class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = [
            "id",
            "registration_number",
            "full_name",
            "birth_date",
            "email",
            "phone",
            "guardian_email",
            "guardian_phone",
            "enrollment_date",
            "is_active",
        ]
        read_only_fields = ["id", "registration_number"]
