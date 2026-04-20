from django.contrib import admin
from .models import Certificado, Projeto
import requests
import base64


def buscar_readme_github(modeladmin, request, queryset):
    for projeto in queryset:
        try:
            # Extrai usuario/repositorio do link
            # Ex: https://github.com/usuario/repo → usuario/repo
            partes = projeto.link_git.rstrip('/').split('github.com/')
            if len(partes) < 2:
                continue
            repo = partes[1]

            # Chama a API do GitHub
            url = f'https://api.github.com/repos/{repo}/readme'
            response = requests.get(url, headers={'Accept': 'application/vnd.github.v3+json'})

            if response.status_code == 200:
                conteudo = response.json().get('content', '')
                readme = base64.b64decode(conteudo).decode('utf-8')
                projeto.descricao = readme
                projeto.save()

        except Exception as e:
            modeladmin.message_user(request, f'Erro em {projeto.nome}: {e}')

buscar_readme_github.short_description = 'Buscar README do GitHub'


@admin.register(Projeto)
class ProjetoAdmin(admin.ModelAdmin):
    actions = [buscar_readme_github]


admin.site.register(Certificado)