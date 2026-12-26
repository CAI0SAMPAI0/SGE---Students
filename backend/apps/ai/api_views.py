from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .services import run_sge_agent


class AgentChatAPIView(APIView):
    def post(self, request):
        message = request.data.get("message", "").strip()
        if not message:
            return Response(
                {"detail": "O campo 'message' é obrigatório."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        try:
            reply = run_sge_agent(message)
        except Exception as exc:
            return Response(
                {"detail": f"Erro ao consultar o agente: {exc}"},
                status=status.HTTP_502_BAD_GATEWAY,
            )

        return Response({"reply": reply}, status=status.HTTP_200_OK)
