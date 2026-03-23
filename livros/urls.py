from django.urls import path
from . import views

app_name = 'livros'

urlpatterns = [
    path('lista/', views.lista_livros, name='lista'),
    path('', views.inicio, name='home'),
    path('criar/', views.criar_livro, name='criar'),
    path('editar/<int:pk>/', views.editar_livro, name='editar'),
    path('detalhes/<int:pk>/', views.detalhes_livro, name='detalhes'),
    path('excluir/<int:pk>/', views.excluir_livro, name='excluir'),
    # fluxo de empréstimos
    path("emprestimos/", views.lista_emprestimos, name="lista_emprestimos"),
    path("emprestar/<int:livro_id>/", views.emprestar_livro, name="emprestar"),
    path("devolver/<int:pk>/", views.devolver_livro, name="devolver"),
    path("meus-emprestimos/", views.meus_emprestimos, name="meus_emprestimos"),
]