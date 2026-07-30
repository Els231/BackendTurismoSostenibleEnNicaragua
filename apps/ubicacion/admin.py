from django.contrib import admin

from .models import (
    Departamento,
    Municipio,
    Comunidad,
    Destino,
    Ubicacion,
)

admin.site.register(Departamento)
admin.site.register(Municipio)
admin.site.register(Comunidad)
admin.site.register(Destino)
admin.site.register(Ubicacion)