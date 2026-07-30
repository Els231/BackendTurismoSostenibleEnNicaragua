from rest_framework import filters
from rest_framework.permissions import IsAuthenticated
from rest_framework.viewsets import ModelViewSet
from django_filters.rest_framework import DjangoFilterBackend

from apps.ubicacion.models import (
    Departamento,
    Municipio,
    Comunidad,
    Destino,
    Ubicacion,
)

from apps.ubicacion.serializers import (
    DepartamentoSerializer,
    MunicipioSerializer,
    ComunidadSerializer,
    DestinoSerializer,
    UbicacionSerializer,
)


class DepartamentoViewSet(ModelViewSet):
    queryset = Departamento.objects.all()
    serializer_class = DepartamentoSerializer

    permission_classes = [IsAuthenticated]

    http_method_names = [
        "get",
        "post",
        "put",
        "patch",
        "delete",
    ]

    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter,
    ]

    search_fields = [
        "nombre",
    ]

    ordering_fields = [
        "nombre",
    ]

    ordering = ["nombre"]


class MunicipioViewSet(ModelViewSet):
    queryset = Municipio.objects.select_related("departamento")
    serializer_class = MunicipioSerializer

    permission_classes = [IsAuthenticated]

    http_method_names = [
        "get",
        "post",
        "put",
        "patch",
        "delete",
    ]

    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter,
    ]

    filterset_fields = [
        "departamento",
    ]

    search_fields = [
        "nombre",
        "departamento__nombre",
    ]

    ordering_fields = [
        "nombre",
    ]

    ordering = ["nombre"]


class ComunidadViewSet(ModelViewSet):
    queryset = Comunidad.objects.select_related("municipio")
    serializer_class = ComunidadSerializer

    permission_classes = [IsAuthenticated]

    http_method_names = [
        "get",
        "post",
        "put",
        "patch",
        "delete",
    ]

    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter,
    ]

    filterset_fields = [
        "municipio",
    ]

    search_fields = [
        "nombre",
        "municipio__nombre",
    ]

    ordering_fields = [
        "nombre",
    ]

    ordering = ["nombre"]


class DestinoViewSet(ModelViewSet):
    queryset = Destino.objects.select_related(
        "comunidad",
        "comunidad__municipio",
        "comunidad__municipio__departamento",
    )

    serializer_class = DestinoSerializer

    permission_classes = [IsAuthenticated]

    http_method_names = [
        "get",
        "post",
        "put",
        "patch",
        "delete",
    ]

    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter,
    ]

    filterset_fields = [
        "tipo_destino",
        "activo",
        "comunidad",
    ]

    search_fields = [
        "nombre",
        "descripcion",
        "comunidad__nombre",
    ]

    ordering_fields = [
        "nombre",
        "fecha_creacion",
    ]

    ordering = ["nombre"]


class UbicacionViewSet(ModelViewSet):
    queryset = Ubicacion.objects.select_related(
        "destino",
    )

    serializer_class = UbicacionSerializer

    permission_classes = [IsAuthenticated]

    http_method_names = [
        "get",
        "post",
        "put",
        "patch",
        "delete",
    ]

    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter,
    ]

    filterset_fields = [
        "destino",
    ]

    search_fields = [
        "direccion",
        "referencia",
        "destino__nombre",
    ]

    ordering_fields = [
        "direccion",
    ]

    ordering = ["direccion"]