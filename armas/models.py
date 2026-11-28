from django.db import models

class Time(models.Model):
    nome = models.CharField(max_length=120)
    ano = models.PositiveIntegerField()
    jogadores = models.CharField(max_length=300)
    conquista = models.CharField(max_length=250)
    fonte = models.URLField(max_length=500)
    favorito = models.BooleanField(default=False)

    def __str__(self):
        return f'{self.nome} ({self.ano})'
