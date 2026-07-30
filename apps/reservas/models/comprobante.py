from django.db import models


class Comprobante(models.Model):

    pago = models.OneToOneField(
        "reservas.Pago",
        on_delete=models.CASCADE,
        related_name="comprobante"
    )

    numero = models.CharField(
        max_length=100,
        unique=True
    )

    codigo_qr = models.ImageField(
        upload_to="comprobantes/qr/",
        blank=True,
        null=True
    )

    archivo_pdf = models.FileField(
        upload_to="comprobantes/pdf/",
        blank=True,
        null=True
    )

    fecha_generacion = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        db_table = "comprobante"

    def __str__(self):
        return self.numero