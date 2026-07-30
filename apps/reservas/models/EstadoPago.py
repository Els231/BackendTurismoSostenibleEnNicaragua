from django.db import models


class EstadoPago(models.Model):

    nombre = models.CharField(
        max_length=50,
        unique=True,
        verbose_name="Nombre"
    )

    descripcion = models.TextField(
        blank=True,
        null=True,
        verbose_name="Descripción"
    )

    activo = models.BooleanField(
        default=True
    )

    fecha_creacion = models.DateTimeField(
        auto_now_add=True
    )

    fecha_actualizacion = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        db_table = "estado_pago"
        verbose_name = "Estado de Pago"
        verbose_name_plural = "Estados de Pago"
        ordering = ["id"]

    def __str__(self):
        return self.nombre