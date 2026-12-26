from django.urls import path
from .api_views import AgentChatAPIView

urlpatterns = [
    path("chat/", AgentChatAPIView.as_view(), name="api_ai_chat"),
]
