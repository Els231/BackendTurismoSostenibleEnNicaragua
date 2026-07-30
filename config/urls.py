"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include

from rest_framework import permissions

from drf_yasg.views import get_schema_view
from drf_yasg import openapi

from django.contrib import admin
from django.urls import include, path

schema_view = get_schema_view(
    openapi.Info(
        title="API Plataforma Inteligente para la Promoción del Turismo Sostenible",
        default_version="v1",
        description="""
Permite administrar:
- Usuarios
- Guías
- Negocios
- Servicios
- Destablecimientos turísticos
- Reservas
- Pagos
- Comentarios
- Calificaciones
- Eventos
- Ubicaciones
""",
        contact=openapi.Contact(
            name="Equipo HackaToons"
        ),
        license=openapi.License(
            name="MIT"
        ),
    ),
    public=True,
    permission_classes=[permissions.AllowAny],
)

urlpatterns = [

    path("admin/", admin.site.urls),

    path("api/usuarios/", include("apps.usuarios.urls")),

    path("api/ubicacion/", include("apps.ubicacion.urls")),

    path("api/negocios/", include("apps.negocios.urls")),

    path("api/reservas/", include("apps.reservas.urls")),

    path("api/interaccion/", include("apps.interaccion.urls")),

    path("api/auth/", include("apps.autenticacion.urls")),

    path("api/auth/", include("apps.autenticacion.urls")),

    path(
        "swagger/",
        schema_view.with_ui("swagger", cache_timeout=0),
        name="schema-swagger-ui",
    ),

    path(
        "redoc/",
        schema_view.with_ui("redoc", cache_timeout=0),
        name="schema-redoc",
    ),
]
