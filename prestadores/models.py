from django.db import models
from tipo_prestadores.models import TipoPrestador
from especialidades.models import Especialidade


class Prestador(models.Model):
  nome = models.CharField(max_length=200)
  codigo_unimed = models.IntegerField(blank=True)
  documento = models.CharField(max_length=20, blank=True)
  tipo_prestador = models.ForeignKey(TipoPrestador, on_delete=models.PROTECT)
  especialidade = models.ManyToManyField(Especialidade, blank=True)
  ativo = models.BooleanField(default=True)
  criado_em = models.DateTimeField(auto_now_add=True)
  
  def __str__(self):
    return self.nome
  