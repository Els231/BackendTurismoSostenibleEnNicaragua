from rest_framework.routers import DefaultRouter

from .view import (
    EstadoReservaViewSet,
    EstadoPagoViewSet,
    MetodoPagoViewSet,
    ReservaViewSet,
    DetalleReservaViewSet,
    PagoViewSet,
    ComprobanteViewSet,
    PaqueteTuristicoViewSet,
    PaqueteDetalleViewSet,
)

router = DefaultRouter()

router.register(r"estados-reserva", EstadoReservaViewSet)
router.register(r"estados-pago", EstadoPagoViewSet)
router.register(r"metodos-pago", MetodoPagoViewSet)
router.register(r"reservas", ReservaViewSet)
router.register(r"detalles-reserva", DetalleReservaViewSet)
router.register(r"pagos", PagoViewSet)
router.register(r"comprobantes", ComprobanteViewSet)
router.register(r"paquetes", PaqueteTuristicoViewSet)
router.register(r"paquetes-detalle", PaqueteDetalleViewSet)

urlpatterns = router.urls