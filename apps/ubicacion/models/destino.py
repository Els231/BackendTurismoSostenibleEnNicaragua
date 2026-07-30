from django.db import models

from django.db import models


class TipoDestino(models.TextChoices):
    PLAYA = "PLAYA", "Playa"
    VOLCAN = "VOLCAN", "Volcán"
    LAGUNA = "LAGUNA", "Laguna"
    LAGO = "LAGO", "Lago"
    ISLA = "ISLA", "Isla"
    RESERVA = "RESERVA", "Reserva Natural"
    CASCADA = "CASCADA", "Cascada"
    CERRO = "CERRO", "Cerro"
    CIUDAD = "CIUDAD", "Ciudad Colonial"
    MIRADOR = "MIRADOR", "Mirador"
    PARQUE = "PARQUE", "Parque"
    OTRO = "OTRO", "Otro"


class Destino(models.Model):

    comunidad = models.ForeignKey(
        "ubicacion.Comunidad",
        on_delete=models.PROTECT,
        related_name="destinos"
    )

    nombre = models.CharField(max_length=150)

    descripcion = models.TextField()

    tipo_destino = models.CharField(
        max_length=20,
        choices=TipoDestino.choices,
        default=TipoDestino.OTRO
    )

    latitud = models.DecimalField(
        max_digits=9,
        decimal_places=6
    )

    longitud = models.DecimalField(
        max_digits=9,
        decimal_places=6
    )

    imagen_principal = models.ImageField(
        upload_to="destinos/",
        blank=True,
        null=True
    )

    activo = models.BooleanField(default=True)

    fecha_creacion = models.DateTimeField(auto_now_add=True)

    fecha_actualizacion = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "destino"
        verbose_name = "Destino"
        verbose_name_plural = "Destinos"
        ordering = ["nombre"]

        constraints = [
            models.UniqueConstraint(
                fields=["comunidad", "nombre"],
                name="uk_comunidad_destino"
            )
        ]

    def __str__(self):
        return self.nombre