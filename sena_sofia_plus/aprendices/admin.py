from django.contrib import admin
from .models import Aprendiz


@admin.register(Aprendiz)
class AprendizAdmin(admin.ModelAdmin):
    list_display = ("documento", "nombre", "apellido", "correo_personal", "telefono", "direccion")
    search_fields = ("documento", "nombre", "apellido", "correo_personal")