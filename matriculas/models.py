from django.db import models


class Matricula(models.Model):

    aluno = models.ForeignKey(
        'alunos.Aluno',
        on_delete=models.CASCADE,
        related_name='matriculas_registradas'
    )

    disciplina = models.ForeignKey(
        'disciplinas.Disciplina',
        on_delete=models.CASCADE,
        related_name='matriculas_registradas'
    )

    numero = models.CharField(
        max_length=20,
        unique=True
    )

    curso = models.CharField(max_length=100)

    data_matricula = models.DateField(
        auto_now_add=True
    )

    situacao = models.CharField(
        max_length=20,
        choices=[
            ('Ativa', 'Ativa'),
            ('Trancada', 'Trancada'),
            ('Cancelada', 'Cancelada')
        ]
    )

    def __str__(self):
        return self.numero