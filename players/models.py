from django.db import models


class Team(models.Model):
    name = models.CharField(max_length=100)
    city = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Player(models.Model):
    POSITIONS = [
        ('GK', 'Goalkeeper'),
        ('DF', 'Defender'),
        ('MF', 'Midfielder'),
        ('FW', 'Forward'),
    ]

    name = models.CharField(max_length=100)
    age = models.PositiveSmallIntegerField()
    position = models.CharField(max_length=2, choices=POSITIONS)
    team = models.ForeignKey(Team, on_delete=models.CASCADE, related_name='players')
    goals = models.IntegerField(default=0)
    assists = models.IntegerField(default=0)
    matches = models.IntegerField(default=0)
    rating = models.FloatField(default=0.0)  # 0-10

    def __str__(self):
        return f"{self.name} ({self.get_position_display()})"