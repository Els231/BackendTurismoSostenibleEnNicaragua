from django.db import models


class PaqueteTuristico(models.Model):

    negocio = models.ForeignKey(
        "negocios.Negocio",
        on_delete=models.CASCADE,
        related_name="paquetes"
    )

    nombre = models.CharField(max_length=200)

    descripcion = models.TextField()

    precio = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    descuento = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=0
    )

    fecha_inicio = models.DateField()

    fecha_fin = models.DateField()

    imagen = models.ImageField(
        upload_to="paquetes/",
        blank=True,
        null=True
    )

    activo = models.BooleanField(default=True)

    fecha_creacion = models.DateTimeField(auto_now_add=True)

    fecha_actualizacion = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "paquete_turistico"

    def __str__(self):
        return self.nombre