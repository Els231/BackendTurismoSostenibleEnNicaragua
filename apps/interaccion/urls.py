from rest_framework.routers import DefaultRouter

from .view import (
    ComentarioViewSet,
    CalificacionViewSet,
    FavoritoViewSet,
    MensajeViewSet,
    NotificacionViewSet,
    RecomendacionAmbientalViewSet,
)

router = DefaultRouter()

router.register(r"comentarios", ComentarioViewSet)
router.register(r"calificaciones", CalificacionViewSet)
router.register(r"favoritos", FavoritoViewSet)
router.register(r"mensajes", MensajeViewSet)
router.register(r"notificaciones", NotificacionViewSet)
router.register(r"recomendaciones", RecomendacionAmbientalViewSet)

urlpatterns = router.urls