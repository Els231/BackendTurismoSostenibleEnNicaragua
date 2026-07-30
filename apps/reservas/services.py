from django.db import transaction

from apps.reservas.models import Reserva


class ReservaService:

    @staticmethod
    @transaction.atomic
    def crear_reserva(serializer, usuario):

        reserva = serializer.save(
            usuario=usuario
        )

        return reserva

    @staticmethod
    @transaction.atomic
    def actualizar_reserva(serializer):

        reserva = serializer.save()

        return reserva

    @staticmethod
    @transaction.atomic
    def eliminar_reserva(reserva):

        reserva.delete()