from rest_framework.routers import DefaultRouter
from django.urls import path, include
from . import views

router = DefaultRouter()
router.register(r'players', views.PlayerViewSet)
router.register(r'teams', views.TeamViewSet)

# ВАЖНО: убираем router.urls из корня, добавляем только API префикс
urlpatterns = [
    path('api/', include(router.urls)),  # API будет по /api/
    path('', views.index, name='index'),  # Главная страница по /
]