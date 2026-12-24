from django.contrib import admin
from .models import Teacher


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = (
        "registration_number",
        "full_name",
        "birth_date",
        "email",
        "admission_date",
        "is_active",
    )

    search_fields = (
        "registration_number",
        "full_name",
        "email",
        "admission_date",
    )

    list_filter = (
        "is_active",
        "admission_date",
    )

    ordering = ("full_name",)
