from django.db import models


class Negocio(models.Model):

    propietario = models.ForeignKey(
        "usuarios.Usuario",
        on_delete=models.CASCADE,
        related_name="negocios"
    )

    categoria = models.ForeignKey(
        "negocios.CategoriaNegocio",
        on_delete=models.PROTECT
    )

    ubicacion = models.ForeignKey(
        "ubicacion.Ubicacion",
        on_delete=models.PROTECT
    )

    nombre = models.CharField(max_length=200)

    descripcion = models.TextField()

    correo = models.EmailField()

    telefono = models.CharField(max_length=20)

    sitio_web = models.URLField(
        blank=True,
        null=True
    )

    facebook = models.URLField(
        blank=True,
        null=True
    )

    instagram = models.URLField(
        blank=True,
        null=True
    )

    whatsapp = models.CharField(
        max_length=20,
        blank=True,
        null=True
    )

    logo = models.ImageField(
        upload_to="negocios/logos/",
        blank=True,
        null=True
    )

    verificado = models.BooleanField(default=False)

    activo = models.BooleanField(default=True)

    fecha_creacion=models.DateTimeField(auto_now_add=True)

    fecha_actualizacion=models.DateTimeField(auto_now=True)

    class Meta:
        db_table="negocio"

    def __str__(self):
        return self.nombre