from django.contrib.admin.views.decorators import staff_member_required
from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404

from .models import Livro
from .forms import LivroForm


@staff_member_required
def cadastrar(request):

    form = LivroForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('listar_livros')

    return render(
        request,
        'livros/cadastrar.html',
        {'form': form}
    )


def listar(request):

    livros = Livro.objects.all().order_by('titulo')

    return render(
        request,
        'livros/listar.html',
        {'livros': livros}
    )


def pesquisar(request):

    termo = request.GET.get('q', '').strip()

    livros = Livro.objects.none()

    if termo:
        livros = Livro.objects.filter(
            Q(titulo__icontains=termo) |
            Q(autor__icontains=termo) |
            Q(editora__icontains=termo) |
            Q(isbn__icontains=termo)
        ).order_by('titulo')

    return render(
        request,
        'livros/pesquisar.html',
        {
            'livros': livros,
            'termo': termo
        }
    )


@staff_member_required
def atualizar(request, id):

    livro = get_object_or_404(Livro, id=id)

    form = LivroForm(
        request.POST or None,
        instance=livro
    )

    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('listar_livros')

    return render(
        request,
        'livros/editar.html',
        {'form': form, 'livro': livro}
    )


@staff_member_required
def excluir(request, id):

    livro = get_object_or_404(Livro, id=id)

    if request.method == 'POST':
        livro.delete()
        return redirect('listar_livros')

    return render(
        request,
        'livros/excluir.html',
        {'livro': livro}
    )