from rest_framework import serializers

from apps.negocios.models import (
    CategoriaNegocio,
    CategoriaServicio,
    Disponibilidad,
    Evento,
    Horario,
    ImagenNegocio,
    ImagenServicio,
    Negocio,
    Promocion,
    Servicio
)

class CategoriaNegocioSerializer(serializers.ModelSerializer):
    class Meta:
        model = CategoriaNegocio
        fields = "__all__"

class CategoriaServicioSerializer(serializers.ModelSerializer):
    class Meta:
        model = CategoriaServicio
        fields = "__all__"

class DisponibilidadSerializer(serializers.ModelSerializer):
    class Meta:
        model = Disponibilidad
        fields = "__all__"

class EventoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Evento
        fields = "__all__"

class HorarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Horario
        fields = "__all__"

class ImagenNegocioSerializer(serializers.ModelSerializer):
    class Meta:
        model = ImagenNegocio
        fields = "__all__"

class ImagenServicioSerializer(serializers.ModelSerializer):
    class Meta:
        model = ImagenServicio
        fields = "__all__"

class NegocioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Negocio
        fields = "__all__"

class PromocionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Promocion
        fields = "__all__"

class ServicioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Servicio
        fields = "__all__"
