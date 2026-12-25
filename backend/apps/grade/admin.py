from django.contrib import admin
from .models import Assessment, Grade


@admin.register(Assessment)
class AssessmentAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "classroom",
        "date",
        "max_score",
        "weight",
    )
    search_fields = (
        "title",
        "classroom__name",
        "classroom__code",
    )
    list_filter = (
        "classroom",
        "date",
    )
    ordering = ("-date", "title")


@admin.register(Grade)
class GradeAdmin(admin.ModelAdmin):
    list_display = (
        "enrollment",
        "assessment",
        "score",
        "updated_at",
    )
    search_fields = (
        "enrollment__student__full_name",
        "enrollment__student__registration_number",
        "assessment__title",
    )
    list_filter = (
        "assessment__classroom",
        "assessment",
    )
    ordering = ("-updated_at",)
