from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView


class AgentChatPageView(LoginRequiredMixin, TemplateView):
    template_name = "ai/chat.html"
