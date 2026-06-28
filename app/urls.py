from django.contrib import admin
from django.urls import path
from especialidades.views import especialidade_create_list_view, especialidade_detail_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('especialidades/', especialidade_create_list_view, name='especialidade-create-list-view'),
    path('especialidades/<int:pk>/', especialidade_detail_view, name='especialidade-detail-view'),    
    
]
