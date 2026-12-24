from django.conf import settings
from django.db import models


class Specialty(models.Model):
    name = models.CharField(max_length=100, unique=True)

    class Meta:
        verbose_name = "Especialidade"
        verbose_name_plural = "Especialidades"
        ordering = ["name"]

    def __str__(self):
        return self.name


class Teacher(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="teacher_profile",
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

    admission_date = models.DateField()
    specialties = models.ManyToManyField(
        Specialty,
        blank=True,
        related_name="teachers",
    )

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Professor"
        verbose_name_plural = "Professores"

    def __str__(self):
        return f"{self.registration_number} - {self.full_name}"
