from rest_framework import filters
from rest_framework.permissions import IsAuthenticated
from rest_framework.viewsets import ModelViewSet
from django_filters.rest_framework import DjangoFilterBackend

from apps.interaccion.models import (
    Comentario,
    Calificacion,
    Favorito,
    Mensaje,
    Notificacion,
    RecomendacionAmbiental,
)

from apps.interaccion.serializers import (
    ComentarioSerializer,
    CalificacionSerializer,
    FavoritoSerializer,
    MensajeSerializer,
    NotificacionSerializer,
    RecomendacionAmbientalSerializer,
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


class ComentarioViewSet(BaseModelViewSet):

    queryset = Comentario.objects.select_related(
        "usuario",
        "negocio",
        "servicio",
        "evento",
    )

    serializer_class = ComentarioSerializer

    filterset_fields = [
        "usuario",
        "negocio",
        "servicio",
        "evento",
    ]

    search_fields = [
        "comentario",
    ]

    ordering_fields = [
        "fecha_creacion",
    ]

    ordering = [
        "-fecha_creacion",
    ]


class CalificacionViewSet(BaseModelViewSet):

    queryset = Calificacion.objects.select_related(
        "usuario",
        "negocio",
        "servicio",
        "evento",
    )

    serializer_class = CalificacionSerializer

    filterset_fields = [
        "usuario",
        "negocio",
        "servicio",
        "evento",
    ]

    ordering_fields = [
        "puntuacion",
        "fecha_creacion",
    ]

    ordering = [
        "-fecha_creacion",
    ]


class FavoritoViewSet(BaseModelViewSet):

    queryset = Favorito.objects.select_related(
        "usuario",
        "destino",
    )

    serializer_class = FavoritoSerializer

    filterset_fields = [
        "usuario",
        "destino",
    ]


class MensajeViewSet(BaseModelViewSet):

    queryset = Mensaje.objects.select_related(
        "remitente",
        "destinatario",
    )

    serializer_class = MensajeSerializer

    filterset_fields = [
        "remitente",
        "destinatario",
    ]

    search_fields = [
        "contenido",
    ]

    ordering = [
        "-fecha_envio",
    ]


class NotificacionViewSet(BaseModelViewSet):

    queryset = Notificacion.objects.select_related(
        "usuario",
    )

    serializer_class = NotificacionSerializer

    filterset_fields = [
        "usuario",
        "leida",
    ]

    ordering = [
        "-fecha_creacion",
    ]


class RecomendacionAmbientalViewSet(BaseModelViewSet):

    queryset = RecomendacionAmbiental.objects.all()

    serializer_class = RecomendacionAmbientalSerializer

    filterset_fields = [
        "activa",
    ]

    search_fields = [
        "titulo",
        "descripcion",
    ]

    ordering = [
        "titulo",
    ]