from django.db import models


class PaqueteDetalle(models.Model):

    paquete = models.ForeignKey(
        "reservas.PaqueteTuristico",
        on_delete=models.CASCADE,
        related_name="detalles"
    )

    servicio = models.ForeignKey(
        "negocios.Servicio",
        on_delete=models.PROTECT,
        related_name="paquetes"
    )

    cantidad = models.PositiveIntegerField(default=1)

    class Meta:
        db_table = "paquete_detalle"

        constraints = [
            models.UniqueConstraint(
                fields=["paquete", "servicio"],
                name="uk_paquete_servicio"
            )
        ]

    def __str__(self):
        return f"{self.paquete} - {self.servicio}"