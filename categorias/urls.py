from django.urls import path
from . import views

app_name = 'categorias'

urlpatterns = [
    path('', views.lista_categorias, name='lista'),
    path('criar/', views.criar_categoria, name='criar'),
    path('editar/<int:pk>/', views.editar_categoria, name='editar'),
    path('excluir/<int:pk>/', views.excluir_categoria, name='excluir'),
]