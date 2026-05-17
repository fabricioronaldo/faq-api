from django.contrib import admin
from django.urls import path
from especialidades.views import especialidade_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('especialidades/', especialidade_view, name='especialidade'),
    
]
