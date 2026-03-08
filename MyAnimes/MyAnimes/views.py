from django.shortcuts import render
from vistos.models import Entrada

def index(request):
    # entradas = Entrada.objects.all()
    filtro_ultimos = Entrada.objects.order_by('-id')[:5] # el '-id' recoge lo inverso a 'id'
    filtro_score = Entrada.objects.order_by('-score')[:5] 
    context = {
        'filtro_ultimos': filtro_ultimos,
        'filtro_score': filtro_score,
    }
    template = 'index.html'
    return render(request, template, context)
