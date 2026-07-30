from django.contrib import admin

from .models import (
    Rol,
    Pais,
    Usuario,
    Guia,
    Bitacora,
)

admin.site.register(Rol)
admin.site.register(Pais)
admin.site.register(Usuario)
admin.site.register(Guia)
admin.site.register(Bitacora)