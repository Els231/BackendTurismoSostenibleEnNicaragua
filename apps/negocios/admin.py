from django.contrib import admin

from .models import (
    CategoriaNegocio,
    CategoriaServicio,
    Negocio,
    Servicio,
    Horario,
    Disponibilidad,
    Promocion,
    Evento,
    ImagenNegocio,
    ImagenServicio,
)

admin.site.register(CategoriaNegocio)
admin.site.register(CategoriaServicio)
admin.site.register(Negocio)
admin.site.register(Servicio)
admin.site.register(Horario)
admin.site.register(Disponibilidad)
admin.site.register(Promocion)
admin.site.register(Evento)
admin.site.register(ImagenNegocio)
admin.site.register(ImagenServicio)