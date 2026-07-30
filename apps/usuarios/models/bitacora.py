from django.db import models


class Bitacora(models.Model):
    
    usuario = models.ForeignKey(
        "usuarios.Usuario",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="bitacoras",
        verbose_name="Usuario"
    )

    accion = models.CharField(
        max_length=150,
        verbose_name="Acción realizada"
    )

    tabla_afectada = models.CharField(
        max_length=100,
        verbose_name="Tabla afectada"
    )

    registro_id = models.PositiveIntegerField(
        null=True,
        blank=True,
        verbose_name="ID del registro afectado"
    )

    descripcion = models.TextField(
        blank=True,
        null=True,
        verbose_name="Descripción"
    )

    direccion_ip = models.GenericIPAddressField(
        null=True,
        blank=True,
        verbose_name="Dirección IP"
    )

    navegador = models.CharField(
        max_length=150,
        null=True,
        blank=True,
        verbose_name="Navegador"
    )

    fecha = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Fecha"
    )


    class Meta:
        db_table = "bitacora"
        verbose_name = "Bitácora"
        verbose_name_plural = "Bitácoras"
        ordering = ["-fecha"]


    def __str__(self):
        return f"{self.accion} - {self.fecha}"