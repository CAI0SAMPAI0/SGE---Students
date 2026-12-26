from django.contrib import admin
from django.shortcuts import redirect
from django.urls import include, path
from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularRedocView,
    SpectacularSwaggerView,
)
from apps.webhooks.webhooks import external_webhook


def root_direct(request):
    if request.user.is_authenticated:
        return redirect("listar_alunos")
    return redirect("login")


urlpatterns = [
    path("admin/", admin.site.urls),
    # Interface Web (Django Templates)
    path("", root_direct, name="root"),
    path("", include("apps.accounts.urls")),
    path("alunos/", include("apps.students.urls")),
    path("professores/", include("apps.teachers.urls")),
    path("turmas/", include("apps.classroom.urls")),
    path("notas/", include("apps.grade.urls")),
    path("ia/", include("apps.ai.urls")),
    # API REST (DRF v1)
    path("api/v1/accounts/", include("apps.accounts.api_urls")),
    path("api/v1/students/", include("apps.students.api_urls")),
    path("api/v1/teachers/", include("apps.teachers.api_urls")),
    path("api/v1/", include("apps.classroom.api_urls")),
    path("api/v1/", include("apps.grade.api_urls")),
    path("api/v1/ai/", include("apps.ai.api_urls")),
    path("api/v1/webhooks/external/", external_webhook, name="api_external_webhook"),
    # Documentação OpenAPI / Swagger
    path("api/v1/schema/", SpectacularAPIView.as_view(), name="schema"),
    path(
        "api/v1/docs/",
        SpectacularSwaggerView.as_view(url_name="schema"),
        name="swagger-ui",
    ),
    path(
        "api/v1/redoc/",
        SpectacularRedocView.as_view(url_name="schema"),
        name="redoc",
    ),
]
