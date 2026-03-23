from django.utils import timezone
from django.shortcuts import get_object_or_404, render, redirect
from livros.models import Emprestimo, Livro
from .forms import LivroForm
from django.contrib import messages
from categorias.models import Categoria
from django.db.models import Q


def excluir_livro(request, pk):
    livro = get_object_or_404(Livro, pk=pk)
    if request.method == "POST":
        livro.delete()
        return redirect("livros:lista")
    return render(
        request,
        "livros/excluir_livro.html",
        {"livro": livro},
    )

def editar_livro(request, pk):
    livro = get_object_or_404(Livro, pk=pk)
    if request.method == "POST":
        form = LivroForm(request.POST, instance=livro)
        if form.is_valid():
            form.save()
            return redirect("livros:lista")
    else:
        form = LivroForm(instance=livro)
    return render(
        request,
        "livros/form_livro.html",
        {"form": form, "titulo": "Editar Categoria"},
    )

def detalhes_livro(request, pk):
    livro = get_object_or_404(Livro, pk=pk)
    return render(
        request,
        "detalhes.html",
        {"livro": livro, "titulo": "Editar Categoria"},
    )

def lista_livros(request):
    livros = Livro.objects.all()
    return render(
        request,
        "livros/lista_livros.html",
        {"livros": livros},
    )

def inicio(request):
    livros = Livro.objects.select_related("autor", "categoria")
    nome = request.GET.get("nome")
    categorias_ids = request.GET.getlist("categoria")
    categorias_ids = [c for c in categorias_ids if c]  # None
    if nome:
        livros = livros.filter(
            Q(titulo__icontains=nome)
            | (
                Q(autor__tipo_usuario="autor")
                & (
                    Q(autor__first_name__icontains=nome)
                    | Q(autor__last_name__icontains=nome)
                    | Q(autor__username__icontains=nome)
                )
            )
        ).distinct()
    if categorias_ids:
        livros = livros.filter(categoria_id__in=categorias_ids)
    categorias = Categoria.objects.all()
    emprestimos_usuario = []
    if request.user.is_authenticated:
        emprestimos_usuario = Emprestimo.objects.filter(
            cliente=request.user,
            ativo=True,  # True é Sim|1 e False é Não|0
        ).values_list("livro_id", flat=True)

    return render(
        request,
        "lista_livros.html",
        {
            "livros": livros,
            "categorias": categorias,
            "categorias_selecionadas": categorias_ids,
            "emprestimos_usuario": emprestimos_usuario,
        },
    )

def criar_livro(request):
    if request.method == "POST":
        form = LivroForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("livros:lista")
    else:
        form = LivroForm()
    return render(request, "livros/criar.html", {"form": form})

def emprestar_livro(request, livro_id):
    livro = get_object_or_404(Livro, id=livro_id)
    # verificar se já existe empréstimo ativo
    emprestimo_existente = Emprestimo.objects.filter(
        livro=livro, cliente=request.user, ativo=True
    ).exists()
    if emprestimo_existente:
        messages.warning(request, "Você já possui este livro emprestado.")
        return redirect("livros:home")
    if livro.estoque <= 0:
        messages.error(request, 
            "Este livro não possui exemplares disponíveis."
        )
        return redirect("livros:home")
    Emprestimo.objects.create(livro=livro, cliente=request.user)
    livro.estoque -= 1
    livro.save()
    messages.success(request, "Livro emprestado com sucesso!")

    return redirect("livros:home")

def devolver_livro(request, pk):
    emprestimo = get_object_or_404(
        Emprestimo, pk=pk, cliente=request.user
    )
    if emprestimo.ativo:
        livro = emprestimo.livro
        livro.estoque += 1
        livro.save()
        emprestimo.ativo = False
        emprestimo.data_devolucao = timezone.now()
        emprestimo.save()
        messages.success(request, "Livro devolvido com sucesso.")

    return redirect("livros:meus_emprestimos")

def lista_emprestimos(request):
    emprestimos = Emprestimo.objects.select_related(
        "livro", "cliente").order_by(
        "-data_emprestimo"
    )
    return render(
        request,
        "livros/emprestimos.html",
        {"emprestimos": emprestimos},
    )

def meus_emprestimos(request):
    emprestimos = (
        Emprestimo.objects.select_related("livro")
        .filter(cliente=request.user)
        .order_by("-data_emprestimo")
    )
    return render(
        request,
        "livros/meus_emprestimos.html",
        {"emprestimos": emprestimos},
    )
