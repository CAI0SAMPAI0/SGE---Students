from django.urls import path
from .views import (
    EnrollmentListView,
    EnrollmentCreateView,
    EnrollmentUpdateView,
    EnrollmentDeleteView,
    ClassroomListView,
    ClassroomDetailView,
    ClassroomCreateView,
    ClassroomUpdateView,
    ClassroomDeleteView,
)

urlpatterns = [
    # Rotas de Matrículas
    path("", EnrollmentListView.as_view(), name="listar_matriculas"),
    path("nova/", EnrollmentCreateView.as_view(), name="cadastrar_matricula"),
    path("<int:pk>/editar/", EnrollmentUpdateView.as_view(), name="editar_matricula"),
    path("<int:pk>/excluir/", EnrollmentDeleteView.as_view(), name="excluir_matricula"),
    # Rotas de Turmas
    path("cursos/", ClassroomListView.as_view(), name="listar_turmas"),
    path("cursos/nova/", ClassroomCreateView.as_view(), name="cadastrar_turma"),
    path("cursos/<int:pk>/", ClassroomDetailView.as_view(), name="detalhar_turma"),
    path("cursos/<int:pk>/editar/", ClassroomUpdateView.as_view(), name="editar_turma"),
    path(
        "cursos/<int:pk>/excluir/", ClassroomDeleteView.as_view(), name="excluir_turma"
    ),
]
