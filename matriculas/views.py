from django.contrib.admin.views.decorators import staff_member_required
from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404

from .models import Matricula
from .forms import MatriculaForm


@staff_member_required
def cadastrar(request):

    form = MatriculaForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('listar_matriculas')

    return render(
        request,
        'matriculas/cadastrar.html',
        {'form': form}
    )


def listar(request):

    matriculas = Matricula.objects.select_related(
        'aluno',
        'disciplina'
    ).order_by('-id')

    return render(
        request,
        'matriculas/listar.html',
        {'matriculas': matriculas}
    )


def pesquisar(request):

    termo = request.GET.get('q', '').strip()

    matriculas = Matricula.objects.none()

    if termo:
        matriculas = Matricula.objects.select_related(
            'aluno',
            'disciplina'
        ).filter(
            Q(numero__icontains=termo) |
            Q(aluno__nome__icontains=termo) |
            Q(disciplina__nome__icontains=termo) |
            Q(curso__icontains=termo) |
            Q(situacao__icontains=termo)
        ).order_by('-id')

    return render(
        request,
        'matriculas/pesquisar.html',
        {
            'matriculas': matriculas,
            'termo': termo
        }
    )


@staff_member_required
def atualizar(request, id):

    matricula = get_object_or_404(Matricula, id=id)

    form = MatriculaForm(
        request.POST or None,
        instance=matricula
    )

    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('listar_matriculas')

    return render(
        request,
        'matriculas/editar.html',
        {'form': form, 'matricula': matricula}
    )


@staff_member_required
def excluir(request, id):

    matricula = get_object_or_404(Matricula, id=id)

    if request.method == 'POST':
        matricula.delete()
        return redirect('listar_matriculas')

    return render(
        request,
        'matriculas/excluir.html',
        {'matricula': matricula}
    )