from django.urls import path
from . import views


urlpatterns = [
    path('cadastrar/', views.cadastrar, name='cadastrar_disciplina'),
    path('listar/', views.listar, name='listar_disciplinas'),
    path('pesquisar/', views.pesquisar, name='pesquisar_disciplina'),
    path('atualizar/<int:id>/', views.atualizar, name='atualizar_disciplina'),
    path('excluir/<int:id>/', views.excluir, name='excluir_disciplina'),
]