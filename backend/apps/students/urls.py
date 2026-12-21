from django.urls import path
from .views import (
    AlunosListView,
    AlunosDetailView,
    AlunoCreateView,
    AlunoUpdateView,
    AlunoDeleteView,
)

urlpatterns = [
    path("", AlunosListView.as_view(), name="listar_alunos"),
    path("<int:pk>/", AlunosDetailView.as_view(), name="detalhar_aluno"),
    path("novo/", AlunoCreateView.as_view(), name="cadastrar_aluno"),
    path("<int:pk>/editar/", AlunoUpdateView.as_view(), name="editar_aluno"),
    path("<int:pk>/excluir/", AlunoDeleteView.as_view(), name="excluir_aluno"),
]
