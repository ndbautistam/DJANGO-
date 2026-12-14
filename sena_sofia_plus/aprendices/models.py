from django.db import models
from usuarios.models import Usuario


class Aprendiz(Usuario):
    programa = models.CharField(max_length=150)
    ficha = models.CharField(max_length=20)
    competencias = models.TextField(blank=True)
    resultados = models.TextField(blank=True)
    fecha_inicio = models.DateField()
    fecha_fin = models.DateField()