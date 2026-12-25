from django import forms
from .models import Classroom


class ClassroomForm(forms.ModelForm):
    class Meta:
        model = Classroom
        fields = [
            "name",
            "code",
            "teachers",
            "max_students",
            "start_date",
            "end_date",
            "is_active",
        ]
        labels = {
            "name": "Nome da turma",
            "code": "Código",
            "teachers": "Professores",
            "max_students": "Limite de vagas",
            "start_date": "Data de início",
            "end_date": "Data de término",
            "is_active": "Turma ativa",
        }
        widgets = {
            "start_date": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
            "end_date": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
        }
