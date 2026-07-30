from rest_framework import filters
from rest_framework.permissions import IsAuthenticated
from rest_framework.viewsets import ModelViewSet
from django_filters.rest_framework import DjangoFilterBackend

from apps.usuarios.models import (
    Usuario,
    Rol,
    Pais,
    Guia,
    Bitacora
)

from apps.usuarios.serializers import (
    UsuarioSerializer,
    RolSerializer,
    PaisSerializer,
    GuiaSerializer,
    BitacoraSerializer
)

class RolViewSet(ModelViewSet):
    queryset = Rol.objects.all().order_by("nombre")
    serializer_class = RolSerializer

    permission_classes = [IsAuthenticated]
    http_method_names = [
        "get",
        "post",
        "put",
        "patch",
        "delete",
    ]

    lookup_field = "pk"

    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter
    ]

    search_fields = [
        "nombre"
    ]

    ordering_fields = [
        "nombre"
    ]

    ordering = ["nombre"]

class PaisViewSet(ModelViewSet):
    queryset = Pais.objects.all().order_by("nombre")
    serializer_class = PaisSerializer

    permission_classes = [IsAuthenticated]

    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter
    ]

    search_fields = [
        "nombre"
    ]

    ordering_fields = [
        "nombre"
    ]

    ordering = ["nombre"]

class UsuarioViewSet(ModelViewSet):
    queryset = Usuario.objects.select_related(
        "rol",
        "pais"
    ).all()

    serializer_class = UsuarioSerializer

    permission_classes = [IsAuthenticated]

    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter
    ]

    filterset_fields = {
        "rol": ["exact"],
        "pais": ["exact"],
        "verificado": ["exact"],
        "activo": ["exact"],
        "fecha_creacion": ["gte", "lte"],
    }

    search_fields = [
        "username",
        "first_name",
        "last_name",
        "email",
        "documento_identidad",
    ]

    ordering_fields = [
        "username",
        "first_name",
        "last_name",
        "fecha_creacion",
    ]

    ordering = [
        "first_name"
    ]

class GuiaViewSet(ModelViewSet):
    queryset = Guia.objects.select_related(
        "usuario"
    )

    serializer_class = GuiaSerializer

    permission_classes = [IsAuthenticated]

    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter
    ]

    filterset_fields = {
        "certificado": ["exact"],
        "idioma_principal": ["exact"],
    }

    search_fields = [
        "usuario__first_name",
        "usuario__last_name",
        "especialidad",
    ]

    ordering_fields = [
        "usuario__first_name",
    ]

    ordering = [
        "usuario__first_name"
    ]

class BitacoraViewSet(ModelViewSet):
    queryset = Bitacora.objects.select_related(
        "usuario"
    )

    serializer_class = BitacoraSerializer

    permission_classes = [IsAuthenticated]

    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter
    ]

    filterset_fields = {
        "accion": ["exact"],
        "fecha": ["gte", "lte"],
    }

    search_fields = [
        "accion",
        "usuario__username",
    ]

    ordering_fields = [
        "fecha",
    ]

    ordering = [
        "-fecha"
    ]

