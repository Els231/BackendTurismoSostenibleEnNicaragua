from django.contrib.auth import authenticate
from rest_framework import serializers


class LoginSerializer(serializers.Serializer):

    username = serializers.CharField()

    password = serializers.CharField(write_only=True)

    def validate(self, attrs):

        username = attrs.get("username")
        password = attrs.get("password")

        usuario = authenticate(
            username=username,
            password=password
        )

        if usuario is None:
            raise serializers.ValidationError(
                "Usuario o contraseña incorrectos."
            )

        attrs["usuario"] = usuario

        return attrs