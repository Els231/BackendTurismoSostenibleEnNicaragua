from rest_framework.routers import DefaultRouter

from .view import (
    DepartamentoViewSet,
    MunicipioViewSet,
    ComunidadViewSet,
    DestinoViewSet,
    UbicacionViewSet,
)

router = DefaultRouter()

router.register(r"departamentos", DepartamentoViewSet)
router.register(r"municipios", MunicipioViewSet)
router.register(r"comunidades", ComunidadViewSet)
router.register(r"destinos", DestinoViewSet)
router.register(r"ubicaciones", UbicacionViewSet)

urlpatterns = router.urls