from django.db import models


class Guia(models.Model):

    usuario = models.OneToOneField(
        "usuarios.Usuario",
        on_delete=models.CASCADE,
        related_name="guia",
        verbose_name="Usuario"
    )

    numero_licencia = models.CharField(
        max_length=50,
        unique=True,
        verbose_name="Número de licencia"
    )

    especialidad = models.CharField(
        max_length=150,
        verbose_name="Especialidad"
    )

    experiencia = models.PositiveIntegerField(
        default=0,
        verbose_name="Años de experiencia"
    )

    idiomas = models.CharField(
        max_length=200,
        verbose_name="Idiomas"
    )

    certificado = models.FileField(
        upload_to="guias/certificados/",
        blank=True,
        null=True,
        verbose_name="Certificado"
    )

    descripcion = models.TextField(
        blank=True,
        null=True,
        verbose_name="Descripción"
    )

    validado = models.BooleanField(
        default=False,
        verbose_name="Validado"
    )

    activo = models.BooleanField(
        default=True,
        verbose_name="Activo"
    )

    fecha_creacion = models.DateTimeField(
        auto_now_add=True
    )

    fecha_actualizacion = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        db_table = "guia"
        verbose_name = "Guía"
        verbose_name_plural = "Guías"
        ordering = ["usuario"]

    def __str__(self):
        return f"{self.usuario.first_name} {self.usuario.last_name}"