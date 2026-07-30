from django.db import models

from django.db import models


class MetodoPago(models.Model):

    nombre = models.CharField(
        max_length=100,
        unique=True,
        verbose_name="Nombre"
    )

    descripcion = models.TextField(
        blank=True,
        null=True,
        verbose_name="Descripción"
    )

    comision = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=0.00,
        verbose_name="Comisión (%)"
    )

    cobra_comision = models.BooleanField(
        default=False,
        verbose_name="¿Aplica comisión?"
    )

    requiere_referencia = models.BooleanField(
        default=False,
        verbose_name="¿Requiere referencia?"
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
        db_table = "metodo_pago"
        verbose_name = "Método de Pago"
        verbose_name_plural = "Métodos de Pago"
        ordering = ["nombre"]

    def __str__(self):
        return self.nombre