from rest_framework.routers import DefaultRouter

from .view import (
    UsuarioViewSet,
    RolViewSet,
    PaisViewSet,
    GuiaViewSet,
    BitacoraViewSet,
)

router = DefaultRouter()

router.register(r"usuarios", UsuarioViewSet)
router.register(r"roles", RolViewSet)
router.register(r"paises", PaisViewSet)
router.register(r"guias", GuiaViewSet)
router.register(r"bitacoras", BitacoraViewSet)

urlpatterns = router.urls