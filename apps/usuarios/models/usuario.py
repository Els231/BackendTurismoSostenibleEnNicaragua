from django.contrib.auth.models import AbstractUser
from django.db import models


class Usuario(AbstractUser):
    """ Modelo personalizado de usuario para la Plataforma Inteligente de Promoción del Turismo Sostenible en Nicaragua. """

    rol = models.ForeignKey(
        "usuarios.Rol",
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="usuarios",
    )

    pais = models.ForeignKey(
        "usuarios.Pais",
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="usuarios",
    )

    documento_identidad = models.CharField(
        max_length=30,
        unique=True,
        null=True,
        blank=True,
        verbose_name="Documento de identidad"
    )

    telefono = models.CharField(
        max_length=20,
        blank=True,
        null=True,
        verbose_name="Teléfono"
    )

    fecha_nacimiento = models.DateField(
        blank=True,
        null=True,
        verbose_name="Fecha de nacimiento"
    )

    foto = models.ImageField(
        upload_to="usuarios/perfiles/",
        blank=True,
        null=True,
        verbose_name="Foto de perfil"
    )

    biografia = models.TextField(
        blank=True,
        null=True,
        verbose_name="Biografía"
    )

    idioma = models.CharField(
        max_length=50,
        default="Español",
        verbose_name="Idioma"
    )

    genero = models.CharField(
        max_length=20,
        blank=True,
        null=True,
        verbose_name="Género"
    )

    verificado = models.BooleanField(
        default=False,
        verbose_name="Usuario verificado"
    )

    acepta_terminos = models.BooleanField(
        default=False,
        verbose_name="Acepta términos y condiciones"
    )

    activo = models.BooleanField(
        default=True,
        verbose_name="Activo"
    )

    fecha_creacion = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Fecha de creación"
    )

    fecha_actualizacion = models.DateTimeField(
        auto_now=True,
        verbose_name="Fecha de actualización"
    )

    class Meta:
        db_table = "usuario"
        verbose_name = "Usuario"
        verbose_name_plural = "Usuarios"
        ordering = ["first_name", "last_name"]

    def __str__(self):
        return f"{self.first_name} {self.last_name}"