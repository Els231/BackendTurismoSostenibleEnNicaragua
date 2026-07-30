from django.db import models


class Horario(models.Model):

    negocio = models.ForeignKey(
        "negocios.Negocio",
        on_delete=models.CASCADE,
        related_name="horarios"
    )

    dia_semana=models.PositiveSmallIntegerField()

    hora_apertura=models.TimeField()

    hora_cierre=models.TimeField()

    abierto=models.BooleanField(default=True)

    class Meta:
        db_table="horario"