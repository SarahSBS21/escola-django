from django.contrib.admin.views.decorators import staff_member_required
from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404

from .models import Aluno
from .forms import AlunoForm


def inicio(request):
    return redirect('index')


@staff_member_required
def cadastrar(request):

    form = AlunoForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('listar_alunos')

    return render(
        request,
        'alunos/cadastrar.html',
        {'form': form}
    )


def listar(request):

    alunos = Aluno.objects.all().order_by('nome')

    return render(
        request,
        'alunos/listar.html',
        {'alunos': alunos}
    )


def pesquisar(request):

    nome = request.GET.get('nome', '').strip()

    alunos = Aluno.objects.none()

    if nome:
        alunos = Aluno.objects.filter(
            Q(nome__icontains=nome) |
            Q(matricula__icontains=nome) |
            Q(email__icontains=nome)
        ).order_by('nome')

    return render(
        request,
        'alunos/pesquisar.html',
        {'alunos': alunos, 'nome': nome}
    )


@staff_member_required
def atualizar(request, id):

    aluno = get_object_or_404(Aluno, id=id)

    form = AlunoForm(
        request.POST or None,
        instance=aluno
    )

    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('listar_alunos')

    return render(
        request,
        'alunos/editar.html',
        {'form': form, 'aluno': aluno}
    )


@staff_member_required
def excluir(request, id):

    aluno = get_object_or_404(Aluno, id=id)

    if request.method == 'POST':
        aluno.delete()
        return redirect('listar_alunos')

    return render(
        request,
        'alunos/excluir.html',
        {'aluno': aluno}
    )