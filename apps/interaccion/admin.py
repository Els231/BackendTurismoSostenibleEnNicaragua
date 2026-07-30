from django.contrib import admin

from .models import (
    Comentario,
    Calificacion,
    Favorito,
    RecomendacionAmbiental,
    Mensaje,
    Notificacion,
)

admin.site.register(Comentario)
admin.site.register(Calificacion)
admin.site.register(Favorito)
admin.site.register(RecomendacionAmbiental)
admin.site.register(Mensaje)
admin.site.register(Notificacion)