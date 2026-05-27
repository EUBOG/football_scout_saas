from django.shortcuts import render  # <- Убедитесь, что эта строка есть
from rest_framework import viewsets
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from .models import Player, Team
from .serializers import PlayerSerializer, TeamSerializer
from .filters import PlayerFilter

class PlayerViewSet(viewsets.ModelViewSet):
    queryset = Player.objects.select_related('team').all()
    serializer_class = PlayerSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class = PlayerFilter
    search_fields = ['name', 'team__name']
    ordering_fields = ['age', 'goals', 'rating', 'name']

class TeamViewSet(viewsets.ModelViewSet):
    queryset = Team.objects.all()
    serializer_class = TeamSerializer
    filter_backends = [SearchFilter]
    search_fields = ['name', 'city']

def index(request):
    return render(request, 'players/index.html')