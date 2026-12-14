from django.contrib import admin
from .models import Curador, Coleccionista, Lote, Puja

admin.site.register(Curador)
admin.site.register(Coleccionista)
admin.site.register(Lote)
admin.site.register(Puja)