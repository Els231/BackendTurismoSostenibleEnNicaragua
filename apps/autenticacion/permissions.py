from rest_framework.permissions import BasePermission


class EsAdministrador(BasePermission):

    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and getattr(request.user, "rol", None)
            and request.user.rol.nombre.lower() == "administrador"
        )


class EsTurista(BasePermission):

    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and getattr(request.user, "rol", None)
            and request.user.rol.nombre.lower() == "turista"
        )


class EsGuia(BasePermission):

    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and getattr(request.user, "rol", None)
            and request.user.rol.nombre.lower() == "guía"
        )


class EsEmprendedor(BasePermission):

    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and getattr(request.user, "rol", None)
            and request.user.rol.nombre.lower() == "emprendedor"
        )