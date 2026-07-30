from rest_framework import filters
from rest_framework.permissions import IsAuthenticated
from rest_framework.viewsets import ModelViewSet
from django_filters.rest_framework import DjangoFilterBackend
from apps.reservas.services import ReservaService

from apps.reservas.models import (
    EstadoReserva,
    EstadoPago,
    MetodoPago,
    Reserva,
    DetalleReserva,
    Pago,
    Comprobante,
    PaqueteTuristico,
    PaqueteDetalle,
)

from apps.reservas.serializers import (
    EstadoReservaSerializer,
    EstadoPagoSerializer,
    MetodoPagoSerializer,
    ReservaSerializer,
    DetalleReservaSerializer,
    PagoSerializer,
    ComprobanteSerializer,
    PaqueteTuristicoSerializer,
    PaqueteDetalleSerializer,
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


class EstadoReservaViewSet(BaseModelViewSet):

    queryset = EstadoReserva.objects.all()
    serializer_class = EstadoReservaSerializer

    search_fields = ["nombre"]
    ordering_fields = ["nombre"]
    ordering = ["nombre"]


class EstadoPagoViewSet(BaseModelViewSet):

    queryset = EstadoPago.objects.all()
    serializer_class = EstadoPagoSerializer

    search_fields = ["nombre"]
    ordering_fields = ["nombre"]
    ordering = ["nombre"]


class MetodoPagoViewSet(BaseModelViewSet):

    queryset = MetodoPago.objects.all()
    serializer_class = MetodoPagoSerializer

    search_fields = ["nombre"]
    ordering_fields = ["nombre"]
    ordering = ["nombre"]


class ReservaViewSet(BaseModelViewSet):

    ordering = [
        "-fecha_reserva",
    ]

    queryset = Reserva.objects.select_related(
        "usuario",
        "estado",
    )

    serializer_class = ReservaSerializer

    filterset_fields = [
        "usuario",
        "estado",
    ]

    search_fields = [
        "usuario__username",
        "codigo",
    ]

    ordering_fields = [
        "fecha_reserva",
        "fecha_creacion",
    ]

    ordering = [
        "-fecha_reserva",
    ]

    def perform_create(self, serializer):
        ReservaService.crear_reserva(
            serializer,
            self.request.user
        )

    def perform_update(self, serializer):
        ReservaService.actualizar_reserva(serializer)

    def perform_destroy(self, instance):
        ReservaService.eliminar_reserva(instance)


class DetalleReservaViewSet(BaseModelViewSet):

    queryset = DetalleReserva.objects.select_related(
        "reserva",
        "servicio",
    )

    serializer_class = DetalleReservaSerializer

    filterset_fields = [
        "reserva",
        "servicio",
    ]


class PagoViewSet(BaseModelViewSet):

    queryset = Pago.objects.select_related(
        "reserva",
        "estado",
        "metodo_pago",
    )

    serializer_class = PagoSerializer

    filterset_fields = [
        "estado",
        "metodo_pago",
    ]

    ordering_fields = [
        "fecha_pago",
    ]

    ordering = [
        "-fecha_pago",
    ]


class ComprobanteViewSet(BaseModelViewSet):

    queryset = Comprobante.objects.select_related(
        "pago",
    )

    serializer_class = ComprobanteSerializer

    filterset_fields = [
        "pago",
    ]


class PaqueteTuristicoViewSet(BaseModelViewSet):

    queryset = PaqueteTuristico.objects.all()

    serializer_class = PaqueteTuristicoSerializer

    filterset_fields = [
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

    ordering = [
        "nombre",
    ]


class PaqueteDetalleViewSet(BaseModelViewSet):

    queryset = PaqueteDetalle.objects.select_related(
        "paquete",
        "servicio",
    )

    serializer_class = PaqueteDetalleSerializer

    filterset_fields = [
        "paquete",
        "servicio",
    ]