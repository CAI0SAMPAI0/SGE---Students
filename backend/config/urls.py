from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect


def root_direct(request):
    if request.user.is_authenticated:
        return redirect("/alunos/")
    return redirect("login")


urlpatterns = [
    path("admin/", admin.site.urls),
    path("", root_direct, name="root"),
    path("", include("apps.accounts.urls")),
    path("alunos/", include("apps.students.urls")),
    path("professores/", include("apps.teachers.urls")),
    path("turmas/", include("apps.classroom.urls")),
    path("notas/", include("apps.grade.urls")),
    # API DRF
    path("api/v1/accounts/", include("apps.accounts.api_urls")),
    path("api/v1/students/", include("apps.students.api_urls")),
    path("api/v1/teachers/", include("apps.teachers.api_urls")),
    path("api/v1/grade/", include("apps.grade.api_urls")),
    path("api/v1/assessment/", include("apps.grade.api_urls")),
    path("api/v1/classroom/", include("apps.classroom.api_urls")),
    path("api/v1/enrollment/", include("apps.classroom.api_urls")),
]
