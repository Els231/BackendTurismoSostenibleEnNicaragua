from django.db import models


class Servicio(models.Model):

    negocio=models.ForeignKey(
        "negocios.Negocio",
        on_delete=models.CASCADE,
        related_name="servicios"
    )

    categoria=models.ForeignKey(
        "negocios.CategoriaServicio",
        on_delete=models.PROTECT
    )

    nombre=models.CharField(max_length=200)

    descripcion=models.TextField()

    precio=models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    capacidad=models.PositiveIntegerField()

    duracion=models.DurationField(
        blank=True,
        null=True
    )

    disponible=models.BooleanField(default=True)

    activo=models.BooleanField(default=True)

    fecha_creacion=models.DateTimeField(auto_now_add=True)

    fecha_actualizacion=models.DateTimeField(auto_now=True)

    class Meta:
        db_table="servicio"

    def __str__(self):
        return self.nombre