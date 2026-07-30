from django.db import models


class Favorito(models.Model):

    usuario = models.ForeignKey(
        "usuarios.Usuario",
        on_delete=models.CASCADE,
        related_name="favoritos"
    )

    destino = models.ForeignKey(
        "ubicacion.Destino",
        on_delete=models.CASCADE,
        related_name="favoritos"
    )

    fecha_creacion = models.DateTimeField(auto_now_add=True)

    class Meta:

        db_table = "favorito"

        constraints = [
            models.UniqueConstraint(
                fields=["usuario", "destino"],
                name="uk_usuario_destino"
            )
        ]

    def __str__(self):
        return f"{self.usuario} - {self.destino}"