from django.contrib import admin

# Register your models here.
from .models import Entrada

admin.site.register(Entrada)
# @admin.register(Entrada)
# class EntradaAdmin(admin.ModelAdmin):
#     fields = [
#         'title', 'rank', 'mal_url', 'image_url', 'image',
#         'score', 'studio', 'episodes', 'genres', 'date_release',
#         'resume', 'review', 'recommends'
#     ]


