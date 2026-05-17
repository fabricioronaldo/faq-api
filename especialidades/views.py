import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from especialidades.models import Especialidade

@csrf_exempt
def especialidade_view(request):
  if request.method == 'GET':
    especialidades = Especialidade.objects.all()
    data = [{'id': especialidade.id, 'nome': especialidade.nome, 'parente_id': especialidade.parente_id, 'ativo': especialidade.ativo}
            for especialidade in especialidades]
    return JsonResponse(data, safe=False)
  
  elif request.method == 'POST':
    data = json.loads(request.body.decode('utf-8'))
    nova_especialidade = Especialidade(nome=data['nome'], parente_id=data['parente_id'], ativo=data['ativo'])
    nova_especialidade.save()
    return JsonResponse(
      {'id': nova_especialidade.id, 'nome': nova_especialidade.nome, 'parente_id': nova_especialidade.parente_id, 'ativo': nova_especialidade.ativo},
      status=201,
    )  
