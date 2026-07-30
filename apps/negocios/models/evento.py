from django.db import models


class Evento(models.Model):

    organizador = models.ForeignKey(
        "negocios.Negocio",
        on_delete=models.CASCADE,
        related_name="eventos",
        verbose_name="Organizador"
    )

    destino = models.ForeignKey(
        "ubicacion.Destino",
        on_delete=models.PROTECT,
        related_name="eventos",
        verbose_name="Destino"
    )

    nombre = models.CharField(
        max_length=200,
        verbose_name="Nombre"
    )

    descripcion = models.TextField(
        verbose_name="Descripción"
    )

    fecha_inicio = models.DateTimeField(
        verbose_name="Fecha de inicio"
    )

    fecha_fin = models.DateTimeField(
        verbose_name="Fecha de finalización"
    )

    capacidad = models.PositiveIntegerField(
        verbose_name="Capacidad máxima"
    )

    cupos_disponibles = models.PositiveIntegerField(
        verbose_name="Cupos disponibles"
    )

    precio = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    imagen = models.ImageField(
        upload_to="eventos/",
        blank=True,
        null=True
    )

    activo = models.BooleanField(default=True)

    fecha_creacion = models.DateTimeField(
        auto_now_add=True
    )

    fecha_actualizacion = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        db_table = "evento"
        verbose_name = "Evento"
        verbose_name_plural = "Eventos"
        ordering = ["fecha_inicio"]

    def __str__(self):
        return self.nombre