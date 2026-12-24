from .models import Student
from .forms import StudentForm
from django.views.generic import (
    CreateView,
    ListView,
    DetailView,
    UpdateView,
    DeleteView,
)
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from config.mixins import AdminOrSecretaryRequiredMixin


class AlunosListView(LoginRequiredMixin, AdminOrSecretaryRequiredMixin, ListView):
    model = Student
    template_name = "students/listar_alunos.html"
    context_object_name = "alunos"

    def get_queryset(self):
        return super().get_queryset().filter(is_active=True).order_by("full_name")


class AlunosDetailView(LoginRequiredMixin, AdminOrSecretaryRequiredMixin, DetailView):
    model = Student
    template_name = "students/detalhar_aluno.html"
    context_object_name = "aluno"


class AlunoCreateView(LoginRequiredMixin, AdminOrSecretaryRequiredMixin, CreateView):
    model = Student
    form_class = StudentForm
    template_name = "students/cadastrar_aluno.html"
    success_url = reverse_lazy("listar_alunos")


class AlunoUpdateView(LoginRequiredMixin, AdminOrSecretaryRequiredMixin, UpdateView):
    model = Student
    form_class = StudentForm
    template_name = "students/editar_aluno.html"
    context_object_name = "aluno"
    success_url = reverse_lazy("listar_alunos")


class AlunoDeleteView(LoginRequiredMixin, AdminOrSecretaryRequiredMixin, DeleteView):
    model = Student
    template_name = "students/confirmar_exclusao.html"
    context_object_name = "aluno"
    success_url = reverse_lazy("listar_alunos")
