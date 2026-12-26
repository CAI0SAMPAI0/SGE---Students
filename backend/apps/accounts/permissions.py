from rest_framework.permissions import BasePermission, SAFE_METHODS


class IsAdminOrSecretary(BasePermission):
    """
    Permite leitura (GET, HEAD, OPTIONS) para qualquer usuário autenticado,
    e escrita (POST, PUT, PATCH, DELETE) apenas para ADMIN ou SECRETARY.
    """

    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        if request.method in SAFE_METHODS:
            return True
        return getattr(request.user, "role", None) in ["ADMIN", "SECRETARY"]
