from django import forms
from .models import Assessment, Grade


class AssessmentForm(forms.ModelForm):
    class Meta:
        model = Assessment
        fields = [
            "classroom",
            "title",
            "date",
            "max_score",
            "weight",
        ]
        widgets = {
            "date": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
            "max_score": forms.NumberInput(attrs={"step": "0.01", "min": "0"}),
            "weight": forms.NumberInput(attrs={"step": "0.01", "min": "0"}),
        }


class GradeForm(forms.ModelForm):
    class Meta:
        model = Grade
        fields = [
            "assessment",
            "enrollment",
            "score",
        ]
        widgets = {
            "score": forms.NumberInput(attrs={"step": "0.01", "min": "0"}),
        }
