from django.db import models


class Disponibilidad(models.Model):

    servicio = models.ForeignKey(
        "negocios.Servicio",
        on_delete=models.CASCADE,
        related_name="disponibilidades",
        verbose_name="Servicio"
    )

    fecha = models.DateField(
        verbose_name="Fecha"
    )

    hora_inicio = models.TimeField(
        blank=True,
        null=True,
        verbose_name="Hora de inicio"
    )

    hora_fin = models.TimeField(
        blank=True,
        null=True,
        verbose_name="Hora de finalización"
    )

    cupos_disponibles = models.PositiveIntegerField(
        verbose_name="Cupos disponibles"
    )

    estado = models.BooleanField(
        default=True,
        verbose_name="Disponible"
    )

    fecha_creacion = models.DateTimeField(
        auto_now_add=True
    )

    fecha_actualizacion = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        db_table = "disponibilidad"
        verbose_name = "Disponibilidad"
        verbose_name_plural = "Disponibilidades"
        ordering = ["fecha", "hora_inicio"]
        constraints = [
            models.UniqueConstraint(
                fields=["servicio", "fecha", "hora_inicio"],
                name="uk_disponibilidad_servicio_fecha_hora"
            )
        ]

    def __str__(self):
        return f"{self.servicio} - {self.fecha}"