from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("apps.accounts.urls")),
    path("alunos/", include("apps.students.urls")),
    path("professores/", include("apps.teachers.urls")),
    path("turmas/", include("apps.classroom.urls")),
]
