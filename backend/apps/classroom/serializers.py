from rest_framework import serializers
from .models import Classroom, Enrollment


class ClassroomSerializer(serializers.ModelSerializer):
    class Meta:
        model = Classroom
        fields = [
            "id",
            "name",
            "max_students",
            "start_date",
            "end_date",
        ]
        read_only_fields = ["id", "name"]


class EnrollmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Enrollment
        fields = ["__all__"]

    def validate(self, attrs):
        classroom = attrs.get("classroom", getattr(self.instance, "classroom", None))
        status = attrs.get("status", getattr(self.instance, "status", None))

        if classroom and status == Enrollment.Status.ACTIVE:
            qs = Enrollment.objects.filter(
                classroom=classroom,
                status=Enrollment.Status.ACTIVE,
            )

            if self.instance:
                qs = qs.exclude(pk=self.instance.pk)

            if qs.count() >= classroom.max_students:
                raise serializers.ValidationError(
                    {
                        "classroom": f"A turma '{classroom.name}' já atingiu o limite máximo de {classroom.max_students} alunos ativos."
                    }
                )

        return attrs
