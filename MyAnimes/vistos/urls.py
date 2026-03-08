from django.urls import path
from . import views

urlpatterns = [
    path('', views.vistos, name='vistos'),
    path('<int:id>', views.detalle, name='detalle'),
    path('buscar/', views.buscar, name='buscar'),
    path('topAnimes/', views.top_animes, name='topAnimes'),

]
