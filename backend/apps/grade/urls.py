from django.urls import path
from .views import (
    AssessmentCreateView,
    AssessmentDeleteView,
    AssessmentDetailView,
    AssessmentListView,
    AssessmentUpdateView,
    GradeCreateView,
    GradeDeleteView,
    GradeListView,
    GradeUpdateView,
)

urlpatterns = [
    # Rotas de Notas
    path("", GradeListView.as_view(), name="listar_notas"),
    path("nova/", GradeCreateView.as_view(), name="cadastrar_nota"),
    path("<int:pk>/editar/", GradeUpdateView.as_view(), name="editar_nota"),
    path("<int:pk>/excluir/", GradeDeleteView.as_view(), name="excluir_nota"),
    # Rotas de Avaliações
    path("avaliacoes/", AssessmentListView.as_view(), name="listar_avaliacoes"),
    path(
        "avaliacoes/nova/", AssessmentCreateView.as_view(), name="cadastrar_avaliacao"
    ),
    path(
        "avaliacoes/<int:pk>/",
        AssessmentDetailView.as_view(),
        name="detalhar_avaliacao",
    ),
    path(
        "avaliacoes/<int:pk>/editar/",
        AssessmentUpdateView.as_view(),
        name="editar_avaliacao",
    ),
    path(
        "avaliacoes/<int:pk>/excluir/",
        AssessmentDeleteView.as_view(),
        name="excluir_avaliacao",
    ),
]
