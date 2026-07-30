from django.db import models


class Promocion(models.Model):

    negocio=models.ForeignKey(
        "negocios.Negocio",
        on_delete=models.CASCADE,
        related_name="promociones"
    )

    titulo=models.CharField(max_length=200)

    descripcion=models.TextField()

    porcentaje=models.DecimalField(
        max_digits=5,
        decimal_places=2
    )

    fecha_inicio=models.DateField()

    fecha_fin=models.DateField()

    activa=models.BooleanField(default=True)

    fecha_creacion=models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table="promocion"