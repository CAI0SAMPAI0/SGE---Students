import random
from django.conf import settings
from django.db import models
from django.utils import timezone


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
        editable=False,
    )
    full_name = models.CharField(max_length=150)
    birth_date = models.DateField()
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=20, blank=True)
    guardian_email = models.EmailField(blank=True)
    guardian_phone = models.CharField(max_length=20, blank=True)
    enrollment_date = models.DateField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def _generate_registration_number(self):
        year = (
            self.enrollment_date.year if self.enrollment_date else timezone.now().year
        )
        while True:
            suffix = random.randint(1000, 99999)
            code = f"{year}{suffix}"
            if not Student.objects.filter(registration_number=code).exists():
                return code

    def save(self, *args, **kwargs):
        if not self.registration_number:
            self.registration_number = self._generate_registration_number()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.registration_number} - {self.full_name}"
