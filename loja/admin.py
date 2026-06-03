from django.contrib import admin
from .models import Produto
# Register your models here.


@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ('nome', 'preco', 'disponivel', 'criado_em')
    list_filter = ('disponivel', 'criado_em')
    search_fields = ('nome', 'descricao')

from .models import Categoria


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('nome',)
    search_fields = ('nome', 'descricao')