from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from apps.usuarios.models import Usuario
from apps.usuarios.serializers import UsuarioSerializer
from rest_framework import serializers
from rest_framework_simplejwt.tokens import RefreshToken

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = Usuario
        fields = [
            "username",
            "password",
            "email",
            "first_name",
            "last_name",
            "rol",
            "pais",
            "documento_identidad",
            "telefono",
            "fecha_nacimiento",
            "foto",
            "biografia",
            "idioma",
            "genero",
            "acepta_terminos",
        ]

    def create(self, validated_data):
        password = validated_data.pop("password")

        usuario = Usuario(**validated_data)
        usuario.set_password(password)
        usuario.save()

        return usuario

class MeSerializer(UsuarioSerializer):

    class Meta(UsuarioSerializer.Meta):
        pass

class LoginSerializer(TokenObtainPairSerializer):

    @classmethod
    def get_token(cls, user):

        token = super().get_token(user)

        token["id"] = user.id
        token["username"] = user.username
        token["rol"] = user.rol.nombre
        token["nombre"] = f"{user.first_name} {user.last_name}"

        return token

    def validate(self, attrs):

        data = super().validate(attrs)

        data["usuario"] = UsuarioSerializer(self.user).data

        return data



class LogoutSerializer(serializers.Serializer):
    refresh = serializers.CharField()

    def save(self):
        token = RefreshToken(self.validated_data["refresh"])
        token.blacklist()