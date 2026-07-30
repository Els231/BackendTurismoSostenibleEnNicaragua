from django.db import models


class DetalleReserva(models.Model):

    reserva = models.ForeignKey(
        "reservas.Reserva",
        on_delete=models.CASCADE,
        related_name="detalles"
    )

    servicio = models.ForeignKey(
        "negocios.Servicio",
        on_delete=models.PROTECT,
        related_name="detalles_reserva",
        blank=True,
        null=True
    )

    paquete = models.ForeignKey(
        "reservas.PaqueteTuristico",
        on_delete=models.PROTECT,
        related_name="detalles_reserva",
        blank=True,
        null=True
    )

    disponibilidad = models.ForeignKey(
        "negocios.Disponibilidad",
        on_delete=models.PROTECT,
        related_name="detalles_reserva",
        blank=True,
        null=True
    )

    precio_unitario = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    cantidad = models.PositiveIntegerField()

    subtotal = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    class Meta:
        db_table = "detalle_reserva"

    def __str__(self):
        return f"Detalle {self.id}"