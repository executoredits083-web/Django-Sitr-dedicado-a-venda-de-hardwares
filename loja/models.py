from django.db import models

class Produto(models.Model):
    nome =models.CharField(max_length=100)
    descricao = models.TextField()
    preco = models.DecimalField(max_digits=10, decimal_places=2)
    disponivel = models.BooleanField(default = True)
    criado_em = models.DateTimeField(auto_now_add = True)
    categoria = models.ForeignKey('Categoria', null=True, blank=True, on_delete=models.CASCADE)
    def __str__(self):
        return self.nome


class Categoria(models.Model):
    nome = models.CharField(max_length=100)
    descricao = models.TextField(blank=True)

    class Meta:
        verbose_name_plural = 'Categorias'

    def __str__(self):
        return self.nome

# Nota: o campo `categoria` será adicionado via migration (AddField)