from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from .models import Aprendiz
from django.shortcuts import render, get_object_or_404


def aprendices(request):
    lista = Aprendiz.objects.all()
    return render(request, "lista_aprendices.html", {
        "aprendices_html": lista,
        "total_aprendices": lista.count(),
    })

def detalle_aprendiz(request, aprendiz_id):
    aprendiz = get_object_or_404(Aprendiz, id=aprendiz_id)
    return render(request, "detalle_aprendiz.html", {
        "aprendiz_html": aprendiz,
    })
