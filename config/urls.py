from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views


urlpatterns = [
    path('admin/', admin.site.urls),
    # rotas de livros
    path('', include('livros.urls')),
    # rotas de categorias
    path('categorias/', include('categorias.urls')),
    # rotas de usuários/autores
    path('pessoas/', include('autores.urls')),

    # autenticação
    # login
    path("login/", auth_views.LoginView.as_view(template_name="auth/login.html"), name="login"),
    # desconectar 
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
]
