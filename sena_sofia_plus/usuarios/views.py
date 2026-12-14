# Importamos las herramientas necesarias
from tempfile import template  # Importamos template
from django.http import HttpResponse, request  # Importamos HttpResponse y request
from django.shortcuts import render  # Importamos render
from django.template import context, loader  # Importamos context y loader

from .models import Usuario  # Importamos el modelo Usuario


# Create your views here.  # Aquí creamos nuestras vistas

def saludar(request):  # Función para mostrar un saludo
    template = loader.get_template('saludar.html')  # Cargamos la plantilla HTML
    return HttpResponse(template.render())  # Retornamos la respuesta al navegador


# 1. Vista para listar todos los usuarios
def usuarios(request):  # Función para mostrar todos los usuarios
    template = loader.get_template('usuarios.html')  # Cargamos la plantilla usuarios.html
    usuarios = Usuario.objects.all().values()  # Consultamos todos los usuarios de la base de datos
    context = {  # Creamos un diccionario para enviar datos al HTML
        'usuarios_html': usuarios,  # Enviamos la lista de usuarios
        'total_usuarios': usuarios.count()  # Contamos el total de usuarios registrados
    }

    return HttpResponse(template.render(context, request))  # Mostramos la plantilla con los datos


# 2. Vista para mostrar el detalle de un único usuario según su ID
def detalle_usuario(request, usuario_id):  # Función para consultar un usuario por su ID
    usuario = Usuario.objects.get(id=usuario_id)  # Buscamos el usuario según su identificador
    template = loader.get_template('detalle_usuario.html')  # Cargamos la plantilla del detalle
    context = {  # Creamos el diccionario para enviar la información
        'usuario': usuario  # Enviamos los datos del usuario encontrado
    }
    return HttpResponse(template.render(context, request))  # Retornamos el detalle al navegador
