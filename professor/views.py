from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.admin.views.decorators import staff_member_required
from .models import Professor
# Create your views here.
def cadastrar(request):

    if request.method == 'POST':
        nome = request.POST['nome']
        disciplina = request.POST['disciplina']
        email = request.POST['email']
        telefone = request.POST['telefone']

        professor = Professor(
            nome=nome,
            disciplina=disciplina,
            email=email,
            telefone=telefone
        )

        professor.save()

        return redirect('listar_professores')

    return render(request, 'professor/cadastrar.html')


def listar(request):

    professores = Professor.objects.all()

    return render(
        request,
        'professor/listar.html',
        {'professores': professores}
    )

@staff_member_required
def atualizar(request, id):

    professor = get_object_or_404(Professor, id=id)

    form = ProfessorForm(
        request.POST if request.method == 'POST' else None,
        instance=professor
    )

    if request.method == 'POST' and form.is_valid():

        form.save()

        return redirect('listar_professores')

    return render(
        request,
        'professor/atualizar.html',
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