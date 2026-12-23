from django.views.generic import (
    CreateView,
    ListView,
    UpdateView,
    DeleteView,
)
from django.urls import reverse_lazy
from .models import Classroom, Enrollment
from django.contrib.auth.mixins import LoginRequiredMixin


class EnrollmentListView(LoginRequiredMixin, ListView):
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


class EnrollmentCreateView(LoginRequiredMixin, CreateView):
    model = Enrollment
    fields = ["student", "classroom", "status"]
    template_name = "classroom/cadastrar_matricula.html"
    success_url = reverse_lazy("listar_matriculas")


class EnrollmentUpdateView(LoginRequiredMixin, UpdateView):
    model = Enrollment
    fields = ["student", "classroom", "status"]
    template_name = "classroom/editar_matricula.html"
    success_url = reverse_lazy("listar_matriculas")


class EnrollmentDeleteView(LoginRequiredMixin, DeleteView):
    model = Enrollment
    template_name = "classroom/excluir_matricula.html"
    context_object_name = "matricula"
    success_url = reverse_lazy("listar_matriculas")
