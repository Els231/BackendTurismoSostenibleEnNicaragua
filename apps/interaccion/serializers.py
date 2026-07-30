from rest_framework import serializers

from apps.interaccion.models import (
    Comentario,
    Calificacion,
    Favorito,
    Mensaje,
    Notificacion,
    RecomendacionAmbiental,
)

class CalificacionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Calificacion
        fields = '__all__'

class ComentarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comentario
        fields = '__all__'

class FavoritoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Favorito
        fields = '__all__'

class MensajeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Mensaje
        fields = '__all__'

class NotificacionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Notificacion
        fields = '__all__'

class RecomendacionAmbientalSerializer(serializers.ModelSerializer):
    class Meta:
        model = RecomendacionAmbiental
        fields = '__all__'
