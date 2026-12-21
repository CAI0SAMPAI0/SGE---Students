from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):

    class Role(models.TextChoices):
        ADMIN = "ADMIN", "Administrador"
        SECRETARY = "SECRETARY", "Secretaria"
        TEACHER = "TEACHER", "Professor"
        STUDENT = "STUDENT", "Aluno"
        GUARDIAN = "GUARDIAN", "Responsável"

    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.STUDENT,
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.get_full_name() or self.username
