from django.db import models

# Create your models here.
class Disciplina(models.Model):

    nome = models.CharField(max_length=100)

    codigo = models.CharField(
        max_length=20,
        unique=True
    )

    carga_horaria = models.PositiveIntegerField()

    professor = models.ForeignKey(
        'professor.Professor',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='disciplinas_ministradas'
    )

    def __str__(self):
        return self.nome