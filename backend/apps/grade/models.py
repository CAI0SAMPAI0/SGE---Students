from django.core.exceptions import ValidationError
from django.db import models


class Assessment(models.Model):
    classroom = models.ForeignKey(
        "classroom.Classroom",
        on_delete=models.CASCADE,
        related_name="assessments",
        verbose_name="Turma",
    )
    title = models.CharField("Título", max_length=150)
    date = models.DateField("Data")
    max_score = models.DecimalField(
        "Nota máxima", max_digits=5, decimal_places=2, default=10.00
    )
    weight = models.DecimalField(
        "Peso", max_digits=5, decimal_places=2, default=1.00
    )
    created_at = models.DateTimeField("Criado em", auto_now_add=True)
    updated_at = models.DateTimeField("Atualizado em", auto_now=True)

    class Meta:
        verbose_name = "Avaliação"
        verbose_name_plural = "Avaliações"

    def __str__(self):
        return f"{self.title} - {self.max_score}"


class Grade(models.Model):
    assessment = models.ForeignKey(
        Assessment,
        on_delete=models.CASCADE,
        related_name="grades",
        verbose_name="Avaliação",
    )
    enrollment = models.ForeignKey(
        "classroom.Enrollment",
        on_delete=models.CASCADE,
        related_name="grades",
        verbose_name="Matrícula",
    )
    score = models.DecimalField("Nota", max_digits=5, decimal_places=2)
    created_at = models.DateTimeField("Criado em", auto_now_add=True)
    updated_at = models.DateTimeField("Atualizado em", auto_now=True)

    class Meta:
        verbose_name = "Nota"
        verbose_name_plural = "Notas"
        constraints = [
            models.UniqueConstraint(
                fields=["assessment", "enrollment"],
                name="unique_grade_per_assessment_enrollment",
            )
        ]

    def clean(self):
        if self.assessment_id and self.score is not None:
            if self.score < 0:
                raise ValidationError({"score": "A nota não pode ser negativa."})
            if self.score > self.assessment.max_score:
                raise ValidationError(
                    {
                        "score": f"A nota não pode ser maior que o valor máximo da avaliação ({self.assessment.max_score})."
                    }
                )

        if self.assessment_id and self.enrollment_id:
            if self.enrollment.classroom_id != self.assessment.classroom_id:
                raise ValidationError(
                    {
                        "enrollment": "Este aluno não está matriculado na turma desta avaliação."
                    }
                )

    def __str__(self):
        return f"{self.enrollment.student} - {self.assessment.title}: {self.score}"