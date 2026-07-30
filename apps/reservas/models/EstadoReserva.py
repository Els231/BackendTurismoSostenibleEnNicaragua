from django.db import models


class EstadoReserva(models.Model):

    nombre = models.CharField(
        max_length=50,
        unique=True,
        verbose_name="Nombre"
    )

    descripcion = models.TextField(
        blank=True,
        null=True
    )

    activo = models.BooleanField(default=True)

    fecha_creacion = models.DateTimeField(auto_now_add=True)

    fecha_actualizacion = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "estado_reserva"
        verbose_name = "Estado de Reserva"
        verbose_name_plural = "Estados de Reserva"
        ordering = ["id"]

    def __str__(self):
        return self.nombre