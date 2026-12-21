from django.conf import settings
from django.db import models


class Student(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="student_profile",
    )

    registration_number = models.CharField(
        max_length=20,
        unique=True,
    )

    full_name = models.CharField(max_length=150)

    birth_date = models.DateField()

    email = models.EmailField(
        blank=True,
    )

    enrollment_date = models.DateField()

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.registration_number} - {self.full_name}"
