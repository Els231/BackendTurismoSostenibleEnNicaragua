from rest_framework import serializers

from apps.usuarios.models import (
    Usuario,
    Rol,
    Pais,
    Guia,
    Bitacora,
)


class RolSerializer(serializers.ModelSerializer):

    class Meta:
        model = Rol
        fields = "__all__"


class PaisSerializer(serializers.ModelSerializer):

    class Meta:
        model = Pais
        fields = "__all__"


class GuiaSerializer(serializers.ModelSerializer):

    class Meta:
        model = Guia
        fields = "__all__"


class BitacoraSerializer(serializers.ModelSerializer):

    class Meta:
        model = Bitacora
        fields = "__all__"


class UsuarioSerializer(serializers.ModelSerializer):

    rol = RolSerializer(read_only=True)
    pais = PaisSerializer(read_only=True)

    class Meta:

        model = Usuario

        exclude = (
            "password",
            "groups",
            "user_permissions",
        )