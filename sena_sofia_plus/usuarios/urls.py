from django.urls import path
from . import views

urlpatterns = [
    path('saludar/', views.saludar, name='saludo'),
    path('lista/', views.usuarios, name='lista_usuarios'),
    # Ruta dinámica: <int:usuario_id> captura un número entero desde la URL y lo pasa como argumento 'id' a la función
    path('detalle/<int:usuario_id>/', views.detalle_usuario, name='detalle_usuario')

]
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('aprendices.urls')),
]
