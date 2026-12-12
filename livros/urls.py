from django.urls import path
from . import views


urlpatterns = [
    path('cadastrar/', views.cadastrar, name='cadastrar_livro'),
    path('listar/', views.listar, name='listar_livros'),
    path('pesquisar/', views.pesquisar, name='pesquisar_livro'),
    path('atualizar/<int:id>/', views.atualizar, name='atualizar_livro'),
    path('excluir/<int:id>/', views.excluir, name='excluir_livro'),
]