from django.shortcuts import get_object_or_404, render, redirect
from .models import Autor
from .forms import AutorCreateForm, AutorUpdateForm, CadastroForm
from django.db.models import Q
from django.contrib.auth import login


# CRUD = Criar + R de ler + U de update + D de delete
def excluir_autor(request, pk):
    autor = get_object_or_404(Autor, pk=pk)
    if request.method == "POST":
        autor.delete()
        return redirect("autores:lista")
    return render(
        request,
        "autores/excluir_autor.html",
        {"autor": autor,"titulo": "Excluir Autor"}
    )

def editar_autor(request, pk):
    autor = get_object_or_404(Autor, pk=pk)
    if request.method == "POST":
        form = AutorUpdateForm(request.POST, instance=autor)
        if form.is_valid():
            form.save()
            return redirect("autores:lista")
    else:
        form = AutorUpdateForm(instance=autor)
    return render(
        request,
        "autores/form_autor.html",
        {"form": form, "titulo": "Editar Autor"},
    )

def lista_autores(request):
    autores = Autor.objects.all()
    nome = request.GET.get("nome")
    tipo = request.GET.get("tipo")
    if nome:
        autores = autores.filter(
            Q(first_name__icontains=nome) |
            Q(last_name__icontains=nome)
        )
    if tipo:
        autores = autores.filter(tipo_usuario=tipo)
    context = {
        "autores": autores,
        "tipos_usuario": Autor.TIPO_USUARIO,  # para popular o select
    }
    return render(
        request,
        "autores/lista_autores.html",
        context,
    )

def criar_autor(request):
    if request.method == 'POST':
        form = AutorCreateForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('autores:lista')
    else:
        form = AutorCreateForm()
    return render(request, 'autores/criar.html', {
        'form': form, 'titulo': 'Cadastro de Pessoa'
    })

def cadastro(request):
    if request.method == "POST":
        form = CadastroForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data["password"])
            user.tipo_usuario = "cliente"
            user.save()
            login(request, user)
            return redirect("livros:home")
    else:
        form = CadastroForm()
    return render(request, "auth/cadastro.html", {"form": form})