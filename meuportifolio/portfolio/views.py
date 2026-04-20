from django.shortcuts import render
from django.utils.safestring import mark_safe
from core.models import Banco
from .models import Certificado, Projeto
import markdown


def home(request):
    banco = Banco.objects.first()
    certificados = Certificado.objects.all()
    return render(request, 'portfolio/home.html', {
        'banco': banco,
        'certificados': certificados,
    })


def projetos(request):
    lista = Projeto.objects.all()
    projetos_convertidos = []
    for projeto in lista:
        projetos_convertidos.append({
            'projeto': projeto,
            'descricao_html': mark_safe(markdown.markdown(projeto.descricao)),
        })
    return render(request, 'portfolio/projetos.html', {
        'projetos': projetos_convertidos,
    })