from django.contrib import admin
from .models import Team, Player

@admin.register(Team)
class TeamAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'city']
    search_fields = ['name']

@admin.register(Player)
class PlayerAdmin(admin.ModelAdmin):
    list_display = ['name', 'age', 'position', 'team', 'goals', 'assists', 'rating']
    list_filter = ['position', 'team']
    search_fields = ['name']
    list_editable = ['goals', 'assists', 'rating']