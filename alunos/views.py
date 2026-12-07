from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.admin.views.decorators import staff_member_required
from .models import Aluno
from .forms import AlunoForm
# Create your views here.

def cadastrar(request):

    if request.method == 'POST':
        nome = request.POST['nome']
        idade = request.POST['idade']
        email = request.POST['email']
        telefone = request.POST['telefone']
        endereco = request.POST['endereco']

        matricula = request.POST['matricula']
        cpf = request.POST['cpf']

        aluno = Aluno(
            nome=nome,
            idade=idade,
            email=email,
            telefone=telefone,
            endereco=endereco,
            matricula=matricula,
            cpf=cpf
        )

        aluno.save()
 

    return render(request, 'alunos/cadastrar.html')


def listar(request):

    alunos = Aluno.objects.all()

    return render(
        request,
        'alunos/listar.html',
        {'alunos': alunos}
    )

@staff_member_required
def atualizar(request, id):

    aluno = get_object_or_404(Aluno, id=id)

    form = AlunoForm(
        request.POST if request.method == 'POST' else None,
        instance=aluno
    )

    if request.method == 'POST' and form.is_valid():

        form.save()

        return redirect('listar_alunos')

    return render(
        request,
        'alunos/atualizar.html',
        {'form': form, 'aluno': aluno}
    )


def pesquisar(request):

    nome = request.GET.get('nome', '')

    alunos = Aluno.objects.filter(
        nome__icontains=nome
    ) if nome else Aluno.objects.none()

    return render(
        request,
        'alunos/pesquisar.html',
        {'alunos': alunos, 'nome': nome}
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

def inicio(request):

    return render(request, 'alunos/inicio.html')

