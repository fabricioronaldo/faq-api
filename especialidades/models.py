from django.db import models


class Especialidade(models.Model):
  nome = models.CharField()
  
  parente = models.ForeignKey(
    'self',
    on_delete=models.CASCADE,
    null=True,
    blank=True,
    related_name='subespecialidades'
  )
  
  ativo = models.BooleanField(default=True)
  
  def __str__(self):
    return self.nome