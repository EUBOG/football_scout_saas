from rest_framework.routers import DefaultRouter
from .views import PlayerViewSet, TeamViewSet

router = DefaultRouter()
router.register(r'players', PlayerViewSet)
router.register(r'teams', TeamViewSet)

urlpatterns = router.urls