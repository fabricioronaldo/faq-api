from django.shortcuts import render

# Create your views here.
class Carro():
  modelo = 'Marea'
  marca = 'Fiat'
  cor = 'Vermelho'
  
  def buzinar(self):
    print( 'Buzinando....')
    
  def acelerar(self):
    print('Acelerando...')
    
    
class Uno(Carro):
  modelo = 'Uno'
  marca = 'Fiat'
  ano = 1992  
  
  
  
uno = Uno()  
Uno.acelerar()