# Mini Sistema de Biblioteca - Base (Django)

Este documento contém a estrutura e o código inicial para o sistema de biblioteca conforme solicitado.

---

## 1. Criação do Projeto

```bash
django-admin startproject biblioteca
cd biblioteca
python manage.py startapp livros
```

Adicione o app em `settings.py`:

```python
INSTALLED_APPS = [
    ...,
    'livros',
]
```

---

## 2. Estrutura Final

```
biblioteca/
│
├── config/
│   └── urls.py
│   └── settings.py
│
├── livros/
│   ├── migrations/
│   ├── templates/
│   │   └── livros/
│   │       ├── base.html
│   │       ├── lista.html
│   │       └── detalhes.html
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
└── manage.py
```

---

## 3. Model: Livro

### `livros/models.py`

```python
from django.db import models


class Livro(models.Model):
    titulo = models.CharField(max_length=200)
    autor = models.CharField(max_length=150)
    descricao = models.TextField()
    data_publicacao = models.DateField()
    categoria = models.CharField(max_length=100)

    def __str__(self):
        return self.titulo
```

Execute:

```bash
python manage.py makemigrations
python manage.py migrate
```

---

## 4. Registro no Admin (Opcional para Testes)

### `livros/admin.py`

```python
from django.contrib import admin
from .models import Livro


@admin.register(Livro)
class LivroAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'autor', 'categoria', 'data_publicacao')
    search_fields = ('titulo', 'autor')
```

---

## 5. Views (Function Based Views)

### `livros/views.py`

```python
from django.shortcuts import render, get_object_or_404
from .models import Livro


def lista_livros(request):
    """
    Exibe a lista de todos os livros
    """
    livros = Livro.objects.all().order_by('titulo')

    context = {
        'livros': livros
    }

    return render(request, 'livros/lista.html', context)


def detalhes_livro(request, livro_id):
    """
    Exibe os detalhes de um livro específico
    """
    livro = get_object_or_404(Livro, id=livro_id)

    context = {
        'livro': livro
    }

    return render(request, 'livros/detalhes.html', context)
```

---

## 6. URLs do App

### `livros/urls.py`

```python
from django.urls import path
from . import views

app_name = 'livros'

urlpatterns = [
    path('', views.lista_livros, name='lista'),
    path('<int:livro_id>/', views.detalhes_livro, name='detalhes'),
]
```

---

## 7. URLs do Projeto

### `biblioteca/urls.py`

```python
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('livros.urls')),
]
```

---

## 8. Templates

Todos os templates ficam em:

```
livros/templates/livros/
```

---

### 8.1 Base Template

### `base.html`

```html
<!DOCTYPE html>
<html lang="pt-br">
<head>
    <meta charset="UTF-8">
    <title>{% block titulo %}Biblioteca{% endblock %}</title>

    <!-- Bootstrap 5 CDN -->
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body class="bg-light">

<nav class="navbar navbar-expand-lg navbar-dark bg-primary mb-4">
    <div class="container">
        <a class="navbar-brand" href="{% url 'livros:lista' %}">Biblioteca</a>
    </div>
</nav>

<div class="container">

    {% block conteudo %}
    {% endblock %}

</div>

<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>
```

---

### 8.2 Lista de Livros

### `lista.html`

```html
{% extends 'livros/base.html' %}

{% block titulo %}Lista de Livros{% endblock %}

{% block conteudo %}

<h1 class="mb-4">Lista de Livros</h1>

<div class="row">

    {% for livro in livros %}
        <div class="col-md-4 mb-4">
            <div class="card h-100 shadow-sm">
                <div class="card-body">
                    <h5 class="card-title">{{ livro.titulo }}</h5>
                    <h6 class="card-subtitle mb-2 text-muted">{{ livro.autor }}</h6>

                    <p class="card-text">
                        {{ livro.descricao|truncatechars:120 }}
                    </p>

                    <a href="{% url 'livros:detalhes' livro.id %}" class="btn btn-primary btn-sm">
                        Ver detalhes
                    </a>
                </div>
            </div>
        </div>
    {% empty %}
        <p>Nenhum livro cadastrado.</p>
    {% endfor %}

</div>

{% endblock %}
```

---

### 8.3 Detalhes do Livro

### `detalhes.html`

```html
{% extends 'livros/base.html' %}

{% block titulo %}{{ livro.titulo }}{% endblock %}

{% block conteudo %}

<div class="card shadow">
    <div class="card-body">

        <h2>{{ livro.titulo }}</h2>
        <h5 class="text-muted">{{ livro.autor }}</h5>

        <hr>

        <p><strong>Categoria:</strong> {{ livro.categoria }}</p>
        <p><strong>Data de publicação:</strong> {{ livro.data_publicacao }}</p>

        <p class="mt-3">{{ livro.descricao }}</p>

        <a href="{% url 'livros:lista' %}" class="btn btn-secondary mt-3">
            Voltar
        </a>

    </div>
</div>

{% endblock %}
```

---

## 9. Boas Práticas Aplicadas

- ✔ Function Based Views
- ✔ Templates organizados no app
- ✔ URLs nomeadas
- ✔ get_object_or_404
- ✔ Reutilização com `{% extends %}`
- ✔ Contextos simples e claros
- ✔ Organização padrão Django

---

## 10. Teste Rápido

Crie um superusuário:

```bash
python manage.py createsuperuser
```

Acesse:

```
/admin
```

Cadastre alguns livros e depois acesse:

```
http://127.0.0.1:8000/
```

---

## Próximos Passos (Evolução)

- CRUD completo
- Django Forms
- Autenticação
- Busca e filtros
- Paginação
- Proteção CSRF
- Mensagens de feedback

---

Se quiser, no próximo passo implementamos o CRUD completo seguindo o mesmo padrão.

