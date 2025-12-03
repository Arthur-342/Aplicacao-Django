from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    return HttpResponse("Olá mundo")

def inicial(request):
    contexto={
        'titulo':'Página Inicial',
        
    }
    return render(request,'polls/index.html',contexto)
def usuarios(request):
    contexto={
        'titulo':'Página de Usuário'
    }
    return render(request,'polls/index.html',contexto)