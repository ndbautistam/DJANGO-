from django.db import models

# Create your models here.

class Usuario (models.Model) :
    documento = models.CharField(max_length= 20, unique= True)
    nombre=models.CharField(max_length=50)
    apellido=models.CharField(max_length=50)
    correo_personal = models.EmailField(unique=True)
    telefono=models.CharField(max_length=10)
    direccion=models.CharField(max_length=100)
    estado=models.BooleanField(default=True)

    def _str_(self):
        return f"{self.nombre} {self.apellido} - {self.documento}"
    