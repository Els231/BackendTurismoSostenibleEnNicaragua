from django.db import models


class CategoriaNegocio(models.Model):

    nombre = models.CharField(
        max_length=100,
        unique=True
    )

    descripcion = models.TextField(
        blank=True,
        null=True
    )

    icono = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )

    activo = models.BooleanField(default=True)

    fecha_creacion = models.DateTimeField(auto_now_add=True)

    fecha_actualizacion = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "categoria_negocio"
        ordering = ["nombre"]

    def __str__(self):
        return self.nombre