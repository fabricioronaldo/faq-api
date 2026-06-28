from django.contrib import admin
from tipo_prestadores.models import TipoPrestador


@admin.register(TipoPrestador)
class AdminTipoPrestador(admin.ModelAdmin):
  list_display = ('id', 'nome')