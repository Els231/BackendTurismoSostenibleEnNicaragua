from django.db import models

from django.db import models


class Comunidad(models.Model):

    municipio = models.ForeignKey(
        "ubicacion.Municipio",
        on_delete=models.PROTECT,
        related_name="comunidades"
    )

    nombre = models.CharField(max_length=150)

    descripcion = models.TextField(
        blank=True,
        null=True
    )

    activo = models.BooleanField(default=True)

    fecha_creacion = models.DateTimeField(auto_now_add=True)

    fecha_actualizacion = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "comunidad"
        verbose_name = "Comunidad"
        verbose_name_plural = "Comunidades"
        ordering = ["nombre"]

        constraints = [
            models.UniqueConstraint(
                fields=["municipio", "nombre"],
                name="uk_municipio_comunidad"
            )
        ]

    def __str__(self):
        return self.nombre