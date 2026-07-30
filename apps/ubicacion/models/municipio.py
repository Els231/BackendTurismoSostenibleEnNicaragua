from django.db import models

from django.db import models


class Municipio(models.Model):

    departamento = models.ForeignKey(
        "ubicacion.Departamento",
        on_delete=models.PROTECT,
        related_name="municipios"
    )

    nombre = models.CharField(max_length=100)

    activo = models.BooleanField(default=True)

    fecha_creacion = models.DateTimeField(auto_now_add=True)

    fecha_actualizacion = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "municipio"
        verbose_name = "Municipio"
        verbose_name_plural = "Municipios"
        ordering = ["nombre"]

        constraints = [
            models.UniqueConstraint(
                fields=["departamento", "nombre"],
                name="uk_departamento_municipio"
            )
        ]

    def __str__(self):
        return self.nombre