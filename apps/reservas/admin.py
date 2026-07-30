from django.contrib import admin

from .models import (
    EstadoReserva,
    EstadoPago,
    MetodoPago,
    PaqueteTuristico,
    PaqueteDetalle,
    Reserva,
    DetalleReserva,
    Pago,
    Comprobante,
)

admin.site.register(EstadoReserva)
admin.site.register(EstadoPago)
admin.site.register(MetodoPago)
admin.site.register(PaqueteTuristico)
admin.site.register(PaqueteDetalle)
admin.site.register(Reserva)
admin.site.register(DetalleReserva)
admin.site.register(Pago)
admin.site.register(Comprobante)