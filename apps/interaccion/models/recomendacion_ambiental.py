from django.db import models


class RecomendacionAmbiental(models.Model):

    titulo = models.CharField(
        max_length=200
    )

    descripcion = models.TextField()

    icono = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )

    activo = models.BooleanField(default=True)

    fecha_creacion = models.DateTimeField(auto_now_add=True)

    fecha_actualizacion = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "recomendacion_ambiental"

    def __str__(self):
        return self.titulo