import hmac
import os
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response

from apps.students.models import Student


@api_view(["POST"])
@permission_classes([AllowAny])
def external_webhook(request):
    expected_secret = os.getenv("WEBHOOK_SECRET")
    if not expected_secret:
        return Response(
            {"detail": "WEBHOOK_SECRET não configurado no servidor."},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )

    received_secret = request.headers.get("X-Webhook-Secret", "")

    if not hmac.compare_digest(received_secret, expected_secret):
        return Response(
            {"detail": "Assinatura inválida."},
            status=status.HTTP_403_FORBIDDEN,
        )

    event_type = request.data.get("event")
    payload = request.data.get("data", {})

    if event_type == "student.payment_confirmed":
        student_id = payload.get("student_id")
        student = Student.objects.filter(pk=student_id).first()
        if not student:
            return Response(
                {"detail": f"Aluno {student_id} não encontrado."},
                status=status.HTTP_404_NOT_FOUND,
            )

        student.is_active = True
        student.save(update_fields=["is_active"])

        return Response(
            {
                "received": True,
                "event": event_type,
                "student": student.full_name,
                "is_active": student.is_active,
            },
            status=status.HTTP_200_OK,
        )

    return Response(
        {"received": True, "ignored": event_type},
        status=status.HTTP_200_OK,
    )
