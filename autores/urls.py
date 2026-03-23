from django.urls import path
from . import views

app_name = 'autores'

urlpatterns = [
    path('', views.lista_autores, name='lista'),
    path('criar/', views.criar_autor, name='criar'),
    path('editar/<int:pk>/', views.editar_autor, name='editar'),
    path('excluir/<int:pk>/', views.excluir_autor, name='excluir'),
    # cadastro (fluxo de login)
    path("cadastro/", views.cadastro, name="cadastro"),
]