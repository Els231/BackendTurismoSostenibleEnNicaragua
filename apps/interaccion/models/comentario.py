from django.db import models


class Comentario(models.Model):

    usuario = models.ForeignKey(
        "usuarios.Usuario",
        on_delete=models.CASCADE,
        related_name="comentarios",
        verbose_name="Usuario"
    )

    negocio = models.ForeignKey(
        "negocios.Negocio",
        on_delete=models.CASCADE,
        related_name="comentarios",
        blank=True,
        null=True
    )

    servicio = models.ForeignKey(
        "negocios.Servicio",
        on_delete=models.CASCADE,
        related_name="comentarios",
        blank=True,
        null=True
    )

    evento = models.ForeignKey(
        "negocios.Evento",
        on_delete=models.CASCADE,
        related_name="comentarios",
        blank=True,
        null=True
    )

    comentario = models.TextField()

    visible = models.BooleanField(default=True)

    fecha_creacion = models.DateTimeField(auto_now_add=True)

    fecha_actualizacion = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "comentario"
        ordering = ["-fecha_creacion"]

    def __str__(self):
        return f"{self.usuario}"