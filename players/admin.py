from django.contrib import admin
from .models import Team, Player


@admin.register(Team)
class TeamAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'city']
    search_fields = ['name', 'city']
    list_filter = ['city']


@admin.register(Player)
class PlayerAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'age', 'position', 'team', 'goals', 'assists', 'rating']
    list_filter = ['position', 'team', 'age']
    search_fields = ['name', 'team__name']
    ordering = ['-rating']

    # Добавляем поля для редактирования прямо в списке
    list_editable = ['goals', 'assists', 'rating']

    # Поля, которые будут отображаться в форме редактирования
    fieldsets = (
        ('Основная информация', {
            'fields': ('name', 'age', 'position', 'team')
        }),
        ('Статистика', {
            'fields': ('goals', 'assists', 'matches', 'rating')
        }),
    )