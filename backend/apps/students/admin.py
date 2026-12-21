from django.contrib import admin
from .models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = (
        "registration_number",
        "full_name",
        "birth_date",
        "email",
        "enrollment_date",
        "is_active",
    )

    search_fields = (
        "registration_number",
        "full_name",
        "email",
    )

    list_filter = (
        "is_active",
        "enrollment_date",
    )

    ordering = ("full_name",)
