from rest_framework import serializers
from .models import Player, Team


class TeamSerializer(serializers.ModelSerializer):
    class Meta:
        model = Team
        fields = ['id', 'name', 'city']


class PlayerSerializer(serializers.ModelSerializer):
    team_name = serializers.CharField(source='team.name', read_only=True)

    class Meta:
        model = Player
        fields = ['id', 'name', 'age', 'position', 'team', 'team_name',
                  'goals', 'assists', 'matches', 'rating']