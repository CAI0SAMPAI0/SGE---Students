from rest_framework import serializers
from .models import Assessment, Grade


class AssessmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Assessment
        fields = [
            "id",
            "classroom",
            "title",
            "date",
            "max_score",
            "weight",
        ]
        read_only_fields = ["id", "title"]


class GradeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Grade
        fields = ["id", "assessment", "enrollment", "score", "created_at", "updated_at"]
        read_only_fields = ["id", "created_at", "updated_at"]

    def validate(self, attrs):
        assessment = attrs.get("assessment", getattr(self.instance, "assessment", None))
        enrollment = attrs.get("enrollment", getattr(self.instance, "enrollment", None))
        score = attrs.get("score", getattr(self.instance, "score", None))

        if assessment and score is not None:
            if score < 0:
                raise serializers.ValidationError(
                    {"score": "A nota não pode ser negativa."}
                )
            if score > assessment.max_score:
                raise serializers.ValidationError(
                    {
                        "score": f"A nota não pode ser maior que o valor máximo da avaliação ({assessment.max_score})."
                    }
                )

        if assessment and enrollment:
            if enrollment.classroom_id != assessment.classroom_id:
                raise serializers.ValidationError(
                    {
                        "enrollment": "Este aluno não está matriculado na turma desta avaliação."
                    }
                )

        return attrs
