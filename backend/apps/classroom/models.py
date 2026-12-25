from django.core.exceptions import ValidationError
from django.db import models


class Classroom(models.Model):
    teachers = models.ManyToManyField(
        "teachers.Teacher",
        blank=True,
        related_name="classrooms",
        verbose_name="Professores",
    )
    name = models.CharField(max_length=255)
    code = models.CharField(max_length=20, unique=True)
    max_students = models.PositiveIntegerField()
    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.code}"


class Enrollment(models.Model):
    class Status(models.TextChoices):
        ACTIVE = "active", "Ativa"
        COMPLETED = "completed", "Concluída"
        CANCELLED = "cancelled", "Cancelado"

    student = models.ForeignKey(
        "students.Student", on_delete=models.CASCADE, related_name="enrollments"
    )
    classroom = models.ForeignKey(
        Classroom, on_delete=models.CASCADE, related_name="enrollments"
    )
    status = models.CharField(
        choices=Status.choices, default=Status.ACTIVE, max_length=20
    )
    enrolled_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["student", "classroom"], name="unique_student_classroom"
            )
        ]
        verbose_name = "Matrícula"
        verbose_name_plural = "Matrículas"

    def __str__(self):
        return f"{self.student} - {self.classroom}"

    def clean(self):
        if self.status == self.Status.ACTIVE and self.classroom_id:
            active_enrollments = self.classroom.enrollments.filter(
                status=self.Status.ACTIVE
            )
            if self.pk:
                active_enrollments = active_enrollments.exclude(pk=self.pk)
            if active_enrollments.count() >= self.classroom.max_students:
                raise ValidationError("Esta turma já atingiu o limite máximo de vagas.")
