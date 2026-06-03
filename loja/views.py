from django.shortcuts import render
from .models import Produto
from .models import Categoria
from django.shortcuts import redirect

from django.http import HttpResponse

def inicio(request):
    return render(request, 'loja/inicio.html')

def produtos(request):
    lista_produtos = Produto.objects.filter(disponivel = True)

    contexto = {
        'produtos': lista_produtos
    }

    return render(request, 'loja/produtos.html',contexto)


def sobre(request):
    return render(request, 'loja/sobre.html')


def catalogo(request):
    categorias = Categoria.objects.prefetch_related('produto_set').all()
    contexto = {'categorias': categorias}
    return render(request, 'loja/catalogo.html', contexto)


def contato(request):
    submitted = False
    if request.method == 'POST':
        nome = request.POST.get('nome')
        mensagem = request.POST.get('mensagem')
        # armazenar marca simples na session para demonstrar uso
        request.session['contato_submitted'] = True
        # armazenar cookie com o nome (exemplo de cookie)
        response = redirect('contato')
        response.set_cookie('contato_nome', nome or '', max_age=3600)
        return response

    if request.session.pop('contato_submitted', False):
        submitted = True

    nome_cookie = request.COOKIES.get('contato_nome', '')
    return render(request, 'loja/contato.html', {'submitted': submitted, 'nome_cookie': nome_cookie})
