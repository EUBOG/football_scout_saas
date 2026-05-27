from django_filters import rest_framework as filters
from .models import Player


class PlayerFilter(filters.FilterSet):
    min_age = filters.NumberFilter(field_name='age', lookup_expr='gte')
    max_age = filters.NumberFilter(field_name='age', lookup_expr='lte')
    min_goals = filters.NumberFilter(field_name='goals', lookup_expr='gte')
    min_rating = filters.NumberFilter(field_name='rating', lookup_expr='gte')
    position = filters.ChoiceFilter(choices=Player.POSITIONS)
    team_name = filters.CharFilter(field_name='team__name', lookup_expr='icontains')

    class Meta:
        model = Player
        fields = ['position', 'min_age', 'max_age', 'min_goals', 'min_rating']