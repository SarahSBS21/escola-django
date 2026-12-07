from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.admin.views.decorators import staff_member_required
from .models import Livro
from .forms import LivroForm

# Create your views here.

def cadastrar(request):

    if request.method == 'POST':
        titulo = request.POST['titulo']
        autor = request.POST['autor']
        editora = request.POST['editora']
        ano_publicacao = request.POST['ano_publicacao']
        isbn = request.POST['isbn']

        livro = Livro(
            titulo=titulo,
            autor=autor,
            editora=editora,
            ano_publicacao=ano_publicacao,
            isbn=isbn
        )

        livro.save()

        return redirect('listar_livros')

    return render(request, 'livros/cadastrar.html')


def listar(request):

    livros = Livro.objects.all()

    return render(
        request,
        'livros/listar.html',
        {'livros': livros}
    )

@staff_member_required
def atualizar(request, id):

    livro = get_object_or_404(Livro, id=id)

    form = LivroForm(
        request.POST if request.method == 'POST' else None,
        instance=livro
    )

    if request.method == 'POST' and form.is_valid():

        form.save()

        return redirect('listar_livros')

    return render(
        request,
        'livros/atualizar.html',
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