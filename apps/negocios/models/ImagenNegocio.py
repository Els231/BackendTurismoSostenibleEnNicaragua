from django.db import models


class ImagenNegocio(models.Model):

    negocio=models.ForeignKey(
        "negocios.Negocio",
        on_delete=models.CASCADE,
        related_name="imagenes"
    )

    imagen=models.ImageField(
        upload_to="negocios/galeria/"
    )

    descripcion=models.CharField(
        max_length=200,
        blank=True,
        null=True
    )

    principal=models.BooleanField(default=False)

    fecha_creacion=models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table="imagen_negocio"