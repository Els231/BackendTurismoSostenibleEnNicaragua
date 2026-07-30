from django.db import models


class Notificacion(models.Model):

    usuario = models.ForeignKey(
        "usuarios.Usuario",
        on_delete=models.CASCADE,
        related_name="notificaciones"
    )

    titulo = models.CharField(
        max_length=200
    )

    descripcion = models.TextField()

    leida = models.BooleanField(default=False)

    fecha = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "notificacion"

    def __str__(self):
        return self.titulo