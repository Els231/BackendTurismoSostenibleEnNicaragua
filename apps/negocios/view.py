from rest_framework import filters
from rest_framework.permissions import IsAuthenticated
from rest_framework.viewsets import ModelViewSet
from django_filters.rest_framework import DjangoFilterBackend

from apps.negocios.models import (
    CategoriaNegocio,
    CategoriaServicio,
    Negocio,
    Servicio,
    Horario,
    Disponibilidad,
    Promocion,
    Evento,
    ImagenNegocio,
    ImagenServicio,
)

from apps.negocios.serializers import (
    CategoriaNegocioSerializer,
    CategoriaServicioSerializer,
    NegocioSerializer,
    ServicioSerializer,
    HorarioSerializer,
    DisponibilidadSerializer,
    PromocionSerializer,
    EventoSerializer,
    ImagenNegocioSerializer,
    ImagenServicioSerializer,
)


class BaseModelViewSet(ModelViewSet):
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


class CategoriaNegocioViewSet(BaseModelViewSet):
    queryset = CategoriaNegocio.objects.all()
    serializer_class = CategoriaNegocioSerializer

    search_fields = ["nombre"]
    ordering_fields = ["nombre"]
    ordering = ["nombre"]


class CategoriaServicioViewSet(BaseModelViewSet):
    queryset = CategoriaServicio.objects.all()
    serializer_class = CategoriaServicioSerializer

    search_fields = ["nombre"]
    ordering_fields = ["nombre"]
    ordering = ["nombre"]


class NegocioViewSet(BaseModelViewSet):
    queryset = Negocio.objects.select_related(
        "categoria",
        "propietario",
        "ubicacion",
    )

    serializer_class = NegocioSerializer

    filterset_fields = [
        "categoria",
        "activo",
    ]

    search_fields = [
        "nombre",
        "descripcion",
        "propietario__username",
    ]

    ordering_fields = [
        "nombre",
        "fecha_creacion",
    ]

    ordering = ["nombre"]


class ServicioViewSet(BaseModelViewSet):
    queryset = Servicio.objects.select_related(
        "negocio",
        "categoria",
    )

    serializer_class = ServicioSerializer

    filterset_fields = [
        "categoria",
        "negocio",
        "activo",
    ]

    search_fields = [
        "nombre",
        "descripcion",
    ]

    ordering_fields = [
        "nombre",
        "precio",
    ]

    ordering = ["nombre"]


class HorarioViewSet(BaseModelViewSet):
    queryset = Horario.objects.select_related("negocio")
    serializer_class = HorarioSerializer

    filterset_fields = ["negocio"]


class DisponibilidadViewSet(BaseModelViewSet):
    queryset = Disponibilidad.objects.select_related("servicio")
    serializer_class = DisponibilidadSerializer

    filterset_fields = [
        "servicio",
        "disponible",
    ]


class PromocionViewSet(BaseModelViewSet):
    queryset = Promocion.objects.select_related("negocio")
    serializer_class = PromocionSerializer

    filterset_fields = [
        "negocio",
        "activa",
    ]

    search_fields = [
        "titulo",
    ]


class EventoViewSet(BaseModelViewSet):
    queryset = Evento.objects.select_related(
        "negocio",
        "organizador",
    )

    serializer_class = EventoSerializer

    filterset_fields = [
        "negocio",
        "activo",
    ]

    search_fields = [
        "titulo",
        "descripcion",
    ]

    ordering_fields = [
        "fecha_inicio",
        "fecha_fin",
    ]

    ordering = [
        "fecha_inicio",
    ]


class ImagenNegocioViewSet(BaseModelViewSet):
    queryset = ImagenNegocio.objects.select_related("negocio")
    serializer_class = ImagenNegocioSerializer

    filterset_fields = ["negocio"]


class ImagenServicioViewSet(BaseModelViewSet):
    queryset = ImagenServicio.objects.select_related("servicio")
    serializer_class = ImagenServicioSerializer

    filterset_fields = ["servicio"]