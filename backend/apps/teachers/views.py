from django.shortcuts import render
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
from .models import Teacher
from .forms import TeacherForm


class ProfessoresListView(LoginRequiredMixin, AdminOrSecretaryRequiredMixin, ListView):
    model = Teacher
    template_name = "teachers/listar_professores.html"
    context_object_name = "professores"

    def get_queryset(self):
        return (
            super()
            .get_queryset()
            .filter(is_active=True)
            .order_by("full_name")
            .prefetch_related("specialties")
        )


class ProfessoresDetailView(
    LoginRequiredMixin, AdminOrSecretaryRequiredMixin, DetailView
):
    model = Teacher
    template_name = "teachers/detalhar_professor.html"
    context_object_name = "professor"

    def get_queryset(self):
        return super().get_queryset().prefetch_related("specialties")


class ProfessoresCreateView(
    LoginRequiredMixin, AdminOrSecretaryRequiredMixin, CreateView
):
    model = Teacher
    form_class = TeacherForm
    template_name = "teachers/cadastrar_professor.html"
    success_url = reverse_lazy("listar_professores")


class ProfessoresUpdateView(
    LoginRequiredMixin, AdminOrSecretaryRequiredMixin, UpdateView
):
    model = Teacher
    form_class = TeacherForm
    template_name = "teachers/editar_professor.html"
    context_object_name = "professor"
    success_url = reverse_lazy("listar_professores")


class ProfessoresDeleteView(
    LoginRequiredMixin, AdminOrSecretaryRequiredMixin, DeleteView
):
    model = Teacher
    template_name = "teachers/confirmar_exclusao.html"
    context_object_name = "professor"
    success_url = reverse_lazy("listar_professores")
