from django.db import models


class Pago(models.Model):

    reserva = models.OneToOneField(
        "reservas.Reserva",
        on_delete=models.CASCADE,
        related_name="pago"
    )

    metodo_pago = models.ForeignKey(
        "reservas.MetodoPago",
        on_delete=models.PROTECT,
        related_name="pagos"
    )

    monto = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    referencia = models.CharField(
        max_length=150,
        blank=True,
        null=True
    )

    estado = models.ForeignKey(
        "reservas.EstadoPago",
        on_delete=models.PROTECT,
        related_name="pagos",
        verbose_name="Estado"
    )

    fecha_pago = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        db_table = "pago"

    def __str__(self):
        return f"Pago {self.id}"