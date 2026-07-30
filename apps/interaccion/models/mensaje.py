from django.db import models


class Mensaje(models.Model):

    remitente = models.ForeignKey(
        "usuarios.Usuario",
        on_delete=models.CASCADE,
        related_name="mensajes_enviados"
    )

    destinatario = models.ForeignKey(
        "usuarios.Usuario",
        on_delete=models.CASCADE,
        related_name="mensajes_recibidos"
    )

    mensaje = models.TextField()

    leido = models.BooleanField(default=False)

    fecha_envio = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "mensaje"

    def __str__(self):
        return f"{self.remitente}"