from django.urls import path
from .views import AgentChatPageView

urlpatterns = [
    path("", AgentChatPageView.as_view(), name="ai_chat"),
]
