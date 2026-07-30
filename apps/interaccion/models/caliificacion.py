from django.db import models


class Calificacion(models.Model):

    usuario = models.ForeignKey(
        "usuarios.Usuario",
        on_delete=models.CASCADE,
        related_name="calificaciones"
    )

    negocio = models.ForeignKey(
        "negocios.Negocio",
        on_delete=models.CASCADE,
        related_name="calificaciones",
        blank=True,
        null=True
    )

    servicio = models.ForeignKey(
        "negocios.Servicio",
        on_delete=models.CASCADE,
        related_name="calificaciones",
        blank=True,
        null=True
    )

    evento = models.ForeignKey(
        "negocios.Evento",
        on_delete=models.CASCADE,
        related_name="calificaciones",
        blank=True,
        null=True
    )

    puntuacion = models.PositiveSmallIntegerField()

    fecha_creacion = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "calificacion"

    def __str__(self):
        return str(self.puntuacion)