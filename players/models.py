from django.db import models


class Team(models.Model):
    name = models.CharField(max_length=100, verbose_name="Название")
    city = models.CharField(max_length=100, verbose_name="Город")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Команда"
        verbose_name_plural = "Команды"


class Player(models.Model):
    POSITIONS = [
        ('GK', 'Вратарь'),
        ('DF', 'Защитник'),
        ('MF', 'Полузащитник'),
        ('FW', 'Нападающий'),
    ]

    name = models.CharField(max_length=100, verbose_name="Имя")
    age = models.PositiveSmallIntegerField(verbose_name="Возраст")
    position = models.CharField(max_length=2, choices=POSITIONS, verbose_name="Позиция")
    team = models.ForeignKey(Team, on_delete=models.CASCADE, related_name='players', verbose_name="Команда")
    goals = models.IntegerField(default=0, verbose_name="Голы")
    assists = models.IntegerField(default=0, verbose_name="Ассисты")
    matches = models.IntegerField(default=0, verbose_name="Матчи")
    rating = models.FloatField(default=0.0, verbose_name="Рейтинг")

    def __str__(self):
        return f"{self.name} ({self.get_position_display()})"

    class Meta:
        verbose_name = "Игрок"
        verbose_name_plural = "Игроки"