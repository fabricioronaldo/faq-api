from django.contrib import admin
from prestadores.models import Prestador


@admin.register(Prestador)
class AdminPrestador(admin.ModelAdmin):
  list_display = ('id','nome','codigo_unimed','documento','tipo_prestador', 'listar_especialidades', 'ativo','criado_em')

  def get_queryset(self, request):
    qs = super().get_queryset(request)

    return qs.prefetch_related(
      'especialidade',
      'especialidade__parente'
    )

  def listar_especialidades(self, obj):

    especialidades = []

    for esp in obj.especialidade.all():

      if esp.parente:
        especialidades.append(
          f'{esp.parente.nome} → {esp.nome}'
        )
      else:
        especialidades.append(
          esp.nome
        )

    return ', '.join(especialidades)

  listar_especialidades.short_description = 'Especialidade'