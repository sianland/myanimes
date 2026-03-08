from django.core.paginator import Paginator
from django.shortcuts import render
from .models import Entrada

# para hacer un ranking a partir de score
from django.db.models import Window, F
from django.db.models.functions import Rank

# Create your views here.
def vistos(request):
    # entradas = Entrada.objects.all().order_by('-id')
    orden = request.GET.get('orden', 'antiguos')
    if orden == 'recientes':
        entradas = Entrada.objects.all().order_by('-id')
    else:
        entradas = Entrada.objects.all().order_by('id')

    paginator = Paginator(entradas, 18)  # 18 animes por página
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'entradas': page_obj,
        'orden': orden,
    }
    template = 'vistos/vistos.html'
    return render(request, template, context)

def detalle(request, id):
    entrada = Entrada.objects.get(id=id)
    # calcular rank: cuántas entradas tienen score mayor
    rank = Entrada.objects.filter(score__gt = entrada.score).count() + 1
    total_entradas = Entrada.objects.count()

    context = {
        "entrada": entrada,
        "rank": rank,
        "total_entradas": total_entradas,
    }

    template = 'vistos/detalle.html'
    return render(request, template, context)

def buscar(request):
    '''
    title__icontains=query hace que la búsqueda no distinga mayúsculas/minúsculas y 
        busque coincidencias parciales.
    Si query está vacío, simplemente devolvemos una lista vacía.
    '''
    query = request.GET.get('q', '')  # Captura el valor de "q" o vacío si no hay
    resultados = Entrada.objects.filter(title__icontains=query) if query else []
    context = {
        'query': query,
        'resultados': resultados,
    } 
    template = 'vistos/buscar.html'
    return render(request, template, context)

def top_animes(request):
    entradas = Entrada.objects.all().order_by('-score')
    context = {
        'entradas': entradas,
    }
    template = 'vistos/top_animes.html'
    return render(request, template, context)
