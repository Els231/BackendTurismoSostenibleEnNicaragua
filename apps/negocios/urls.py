from rest_framework.routers import DefaultRouter

from .view import (
    CategoriaNegocioViewSet,
    CategoriaServicioViewSet,
    NegocioViewSet,
    ServicioViewSet,
    HorarioViewSet,
    DisponibilidadViewSet,
    EventoViewSet,
    PromocionViewSet,
    ImagenNegocioViewSet,
    ImagenServicioViewSet,
)

router = DefaultRouter()

router.register(r"categorias-negocio", CategoriaNegocioViewSet)
router.register(r"categorias-servicio", CategoriaServicioViewSet)
router.register(r"negocios", NegocioViewSet)
router.register(r"servicios", ServicioViewSet)
router.register(r"horarios", HorarioViewSet)
router.register(r"disponibilidades", DisponibilidadViewSet)
router.register(r"eventos", EventoViewSet)
router.register(r"promociones", PromocionViewSet)
router.register(r"imagenes-negocio", ImagenNegocioViewSet)
router.register(r"imagenes-servicio", ImagenServicioViewSet)

urlpatterns = router.urls