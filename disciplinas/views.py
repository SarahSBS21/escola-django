from django.contrib.admin.views.decorators import staff_member_required
from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404

from .models import Disciplina
from .forms import DisciplinaForm
# Create your views here.

@staff_member_required
def cadastrar(request):

    form = DisciplinaForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('listar_disciplinas')

    return render(
        request,
        'disciplinas/cadastrar.html',
        {'form': form}
    )


def listar(request):

    disciplinas = Disciplina.objects.select_related(
        'professor'
    ).order_by('nome')

    return render(
        request,
        'disciplinas/listar.html',
        {'disciplinas': disciplinas}
    )


def pesquisar(request):

    termo = request.GET.get('q', '').strip()

    disciplinas = Disciplina.objects.none()

    if termo:
        disciplinas = Disciplina.objects.select_related(
            'professor'
        ).filter(
            Q(nome__icontains=termo) |
            Q(codigo__icontains=termo) |
            Q(professor__nome__icontains=termo)
        ).order_by('nome')

    return render(
        request,
        'disciplinas/pesquisar.html',
        {
            'disciplinas': disciplinas,
            'termo': termo
        }
    )


@staff_member_required
def atualizar(request, id):

    disciplina = get_object_or_404(Disciplina, id=id)

    form = DisciplinaForm(
        request.POST or None,
        instance=disciplina
    )

    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('listar_disciplinas')

    return render(
        request,
        'disciplinas/editar.html',
        {'form': form, 'disciplina': disciplina}
    )


@staff_member_required
def excluir(request, id):

    disciplina = get_object_or_404(Disciplina, id=id)

    if request.method == 'POST':
        disciplina.delete()
        return redirect('listar_disciplinas')

    return render(
        request,
        'disciplinas/excluir.html',
        {'disciplina': disciplina}
    )