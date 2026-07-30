from django.db import models

from django.db import models


class Ubicacion(models.Model):

    destino = models.ForeignKey(
        "ubicacion.Destino",
        on_delete=models.PROTECT,
        related_name="ubicaciones"
    )

    direccion = models.CharField(max_length=255)

    punto_referencia = models.TextField(
        blank=True,
        null=True
    )

    latitud = models.DecimalField(
        max_digits=9,
        decimal_places=6
    )

    longitud = models.DecimalField(
        max_digits=9,
        decimal_places=6
    )

    activo = models.BooleanField(default=True)

    fecha_creacion = models.DateTimeField(auto_now_add=True)

    fecha_actualizacion = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "ubicacion"
        verbose_name = "Ubicación"
        verbose_name_plural = "Ubicaciones"

    def __str__(self):
        return self.direccion