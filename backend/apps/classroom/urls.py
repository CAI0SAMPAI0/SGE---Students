from django.urls import path
from .views import (
    EnrollmentListView,
    EnrollmentCreateView,
    EnrollmentUpdateView,
    EnrollmentDeleteView,
)

urlpatterns = [
    path("", EnrollmentListView.as_view(), name="listar_matriculas"),
    path("nova/", EnrollmentCreateView.as_view(), name="cadastrar_matricula"),
    path("<int:pk>/editar/", EnrollmentUpdateView.as_view(), name="editar_matricula"),
    path("<int:pk>/excluir/", EnrollmentDeleteView.as_view(), name="excluir_matricula"),
]
