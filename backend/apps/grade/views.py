from config.mixins import AdminOrSecretaryRequiredMixin
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    ListView,
    UpdateView,
)

from .forms import AssessmentForm, GradeForm
from .models import Assessment, Grade


class AssessmentListView(LoginRequiredMixin, AdminOrSecretaryRequiredMixin, ListView):
    model = Assessment
    template_name = "grade/listar_avaliacoes.html"
    context_object_name = "avaliacoes"

    def get_queryset(self):
        return (
            super()
            .get_queryset()
            .select_related("classroom")
            .order_by("-date", "title")
        )


class AssessmentDetailView(
    LoginRequiredMixin, AdminOrSecretaryRequiredMixin, DetailView
):
    model = Assessment
    template_name = "grade/detalhar_avaliacao.html"
    context_object_name = "avaliacao"

    def get_queryset(self):
        return (
            super()
            .get_queryset()
            .select_related("classroom")
            .prefetch_related("grades__enrollment__student")
        )


class AssessmentCreateView(
    LoginRequiredMixin, AdminOrSecretaryRequiredMixin, CreateView
):
    model = Assessment
    form_class = AssessmentForm
    template_name = "grade/cadastrar_avaliacao.html"
    success_url = reverse_lazy("listar_avaliacoes")


class AssessmentUpdateView(
    LoginRequiredMixin, AdminOrSecretaryRequiredMixin, UpdateView
):
    model = Assessment
    form_class = AssessmentForm
    template_name = "grade/editar_avaliacao.html"
    context_object_name = "avaliacao"
    success_url = reverse_lazy("listar_avaliacoes")


class AssessmentDeleteView(
    LoginRequiredMixin, AdminOrSecretaryRequiredMixin, DeleteView
):
    model = Assessment
    template_name = "grade/excluir_avaliacao.html"
    context_object_name = "avaliacao"
    success_url = reverse_lazy("listar_avaliacoes")


class GradeListView(LoginRequiredMixin, AdminOrSecretaryRequiredMixin, ListView):
    model = Grade
    template_name = "grade/listar_notas.html"
    context_object_name = "notas"

    def get_queryset(self):
        return (
            super()
            .get_queryset()
            .select_related(
                "assessment",
                "assessment__classroom",
                "enrollment",
                "enrollment__student",
            )
            .order_by("-updated_at")
        )


class GradeCreateView(LoginRequiredMixin, AdminOrSecretaryRequiredMixin, CreateView):
    model = Grade
    form_class = GradeForm
    template_name = "grade/cadastrar_nota.html"
    success_url = reverse_lazy("listar_notas")


class GradeUpdateView(LoginRequiredMixin, AdminOrSecretaryRequiredMixin, UpdateView):
    model = Grade
    form_class = GradeForm
    template_name = "grade/editar_nota.html"
    context_object_name = "nota"
    success_url = reverse_lazy("listar_notas")


class GradeDeleteView(LoginRequiredMixin, AdminOrSecretaryRequiredMixin, DeleteView):
    model = Grade
    template_name = "grade/excluir_nota.html"
    context_object_name = "nota"
    success_url = reverse_lazy("listar_notas")
