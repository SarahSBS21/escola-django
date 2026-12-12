from django.urls import path
from . import views


urlpatterns = [
    path('cadastrar/', views.cadastrar, name='cadastrar_professor'),
    path('listar/', views.listar, name='listar_professores'),
    path('pesquisar/', views.pesquisar, name='pesquisar_professor'),
    path('atualizar/<int:id>/', views.atualizar, name='atualizar_professor'),
    path('excluir/<int:id>/', views.excluir, name='excluir_professor'),
]