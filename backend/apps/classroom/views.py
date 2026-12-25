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

from .forms import ClassroomForm
from .models import Classroom, Enrollment


class EnrollmentListView(LoginRequiredMixin, AdminOrSecretaryRequiredMixin, ListView):
    model = Enrollment
    template_name = "classroom/listar_matriculas.html"
    context_object_name = "matriculas"

    def get_queryset(self):
        return (
            super()
            .get_queryset()
            .select_related("student", "classroom")
            .order_by("-enrolled_at")
        )


class EnrollmentCreateView(
    LoginRequiredMixin, AdminOrSecretaryRequiredMixin, CreateView
):
    model = Enrollment
    fields = ["student", "classroom", "status"]
    template_name = "classroom/cadastrar_matricula.html"
    success_url = reverse_lazy("listar_matriculas")


class EnrollmentUpdateView(
    LoginRequiredMixin, AdminOrSecretaryRequiredMixin, UpdateView
):
    model = Enrollment
    fields = ["student", "classroom", "status"]
    template_name = "classroom/editar_matricula.html"
    success_url = reverse_lazy("listar_matriculas")


class EnrollmentDeleteView(
    LoginRequiredMixin, AdminOrSecretaryRequiredMixin, DeleteView
):
    model = Enrollment
    template_name = "classroom/excluir_matricula.html"
    context_object_name = "matricula"
    success_url = reverse_lazy("listar_matriculas")


class ClassroomListView(LoginRequiredMixin, AdminOrSecretaryRequiredMixin, ListView):
    model = Classroom
    template_name = "classroom/listar_turmas.html"
    context_object_name = "turmas"

    def get_queryset(self):
        return (
            super()
            .get_queryset()
            .prefetch_related("teachers")
            .order_by("-created_at")
        )


class ClassroomDetailView(LoginRequiredMixin, DetailView):
    model = Classroom
    template_name = "classroom/detalhar_turma.html"
    context_object_name = "turma"

    def get_queryset(self):
        return (
            super()
            .get_queryset()
            .prefetch_related("teachers", "enrollments__student")
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        matriculas_ativas = self.object.enrollments.filter(
            status=Enrollment.Status.ACTIVE
        ).count()
        context["vagas_ocupadas"] = matriculas_ativas
        context["vagas_restantes"] = max(
            0, self.object.max_students - matriculas_ativas
        )
        return context


class ClassroomCreateView(
    LoginRequiredMixin, AdminOrSecretaryRequiredMixin, CreateView
):
    model = Classroom
    form_class = ClassroomForm
    template_name = "classroom/cadastrar_turma.html"
    success_url = reverse_lazy("listar_turmas")


class ClassroomUpdateView(
    LoginRequiredMixin, AdminOrSecretaryRequiredMixin, UpdateView
):
    model = Classroom
    form_class = ClassroomForm
    template_name = "classroom/editar_turma.html"
    context_object_name = "turma"
    success_url = reverse_lazy("listar_turmas")


class ClassroomDeleteView(
    LoginRequiredMixin, AdminOrSecretaryRequiredMixin, DeleteView
):
    model = Classroom
    template_name = "classroom/excluir_turma.html"
    context_object_name = "turma"
    success_url = reverse_lazy("listar_turmas")
