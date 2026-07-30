from django.db import models


class Reserva(models.Model):

    usuario = models.ForeignKey(
        "usuarios.Usuario",
        on_delete=models.CASCADE,
        related_name="reservas"
    )

    estado = models.ForeignKey(
        "reservas.EstadoReserva",
        on_delete=models.PROTECT,
        related_name="reservas"
    )

    fecha_reserva = models.DateTimeField(
        auto_now_add=True
    )

    codigo = models.CharField(max_length=20, unique=True)

    cantidad_personas = models.PositiveIntegerField()

    subtotal = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    descuento = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    impuesto = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    total = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    observacion = models.TextField(
        blank=True,
        null=True
    )

    fecha_creacion = models.DateTimeField(auto_now_add=True)

    fecha_actualizacion = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "reserva"

    def __str__(self):
        return f"Reserva #{self.id}"