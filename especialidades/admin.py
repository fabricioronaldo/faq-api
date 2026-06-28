from django.contrib import admin
from especialidades.models import Especialidade


@admin.register(Especialidade)
class EspecialidadeAdmin(admin.ModelAdmin):
  list_display = ('id', 'nome', 'parente_id', 'ativo')
  search_fields = ('nome',)