from django.contrib.admin.views.decorators import staff_member_required
from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404

from .models import Professor
from .forms import ProfessorForm


@staff_member_required
def cadastrar(request):

    form = ProfessorForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('listar_professores')

    return render(
        request,
        'professor/cadastrar.html',
        {'form': form}
    )


def listar(request):

    professores = Professor.objects.all().order_by('nome')

    return render(
        request,
        'professor/listar.html',
        {'professores': professores}
    )


def pesquisar(request):

    termo = request.GET.get('q', '').strip()

    professores = Professor.objects.none()

    if termo:
        professores = Professor.objects.filter(
            Q(nome__icontains=termo) |
            Q(disciplina__icontains=termo) |
            Q(email__icontains=termo)
        ).order_by('nome')

    return render(
        request,
        'professor/pesquisar.html',
        {
            'professores': professores,
            'termo': termo
        }
    )


@staff_member_required
def atualizar(request, id):

    professor = get_object_or_404(Professor, id=id)

    form = ProfessorForm(
        request.POST or None,
        instance=professor
    )

    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('listar_professores')

    return render(
        request,
        'professor/editar.html',
        {'form': form, 'professor': professor}
    )


@staff_member_required
def excluir(request, id):

    professor = get_object_or_404(Professor, id=id)

    if request.method == 'POST':
        professor.delete()
        return redirect('listar_professores')

    return render(
        request,
        'professor/excluir.html',
        {'professor': professor}
    )