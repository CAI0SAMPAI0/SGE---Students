from django.urls import path
from .views import (
    ProfessoresListView,
    ProfessoresDetailView,
    ProfessoresCreateView,
    ProfessoresUpdateView,
    ProfessoresDeleteView,
)

urlpatterns = [
    path("", ProfessoresListView.as_view(), name="listar_professores"),
    path("<int:pk>/", ProfessoresDetailView.as_view(), name="detalhar_professores"),
    path("novo/", ProfessoresCreateView.as_view(), name="cadastrar_professores"),
    path(
        "<int:pk>/editar/", ProfessoresUpdateView.as_view(), name="editar_professores"
    ),
    path(
        "<int:pk>/excluir/", ProfessoresDeleteView.as_view(), name="excluir_professores"
    ),
]
