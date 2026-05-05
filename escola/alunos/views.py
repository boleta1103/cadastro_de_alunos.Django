from django.shortcuts import render
from .models import aluno
# Create your views here.
def listar_alunos(request):
    alunos = aluno.objects.all() #BUSCA NO BANCO
    return render(request, 'alunos/lista.html', {'alunos': alunos})
