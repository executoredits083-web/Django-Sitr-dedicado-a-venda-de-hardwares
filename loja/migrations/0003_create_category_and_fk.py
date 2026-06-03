from django.db import migrations, models


def create_categories_and_assign(apps, schema_editor):
    Categoria = apps.get_model('loja', 'Categoria')
    Produto = apps.get_model('loja', 'Produto')

    consoles = Categoria.objects.create(nome='Consoles', descricao='Videogames e consoles')
    acessorios = Categoria.objects.create(nome='Acessórios', descricao='Controles e fones')
    cabos = Categoria.objects.create(nome='Cabos', descricao='Cabos e adaptadores')

    # associar produtos existentes por nome
    Produto.objects.filter(nome__icontains='Console').update(categoria=consoles)
    Produto.objects.filter(nome__icontains='Joystick').update(categoria=acessorios)
    Produto.objects.filter(nome__icontains='Fone').update(categoria=acessorios)
    Produto.objects.filter(nome__icontains='Cabo').update(categoria=cabos)


class Migration(migrations.Migration):

    dependencies = [
        ('loja', '0002_create_products'),
    ]

    operations = [
        migrations.CreateModel(
            name='Categoria',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('nome', models.CharField(max_length=100)),
                ('descricao', models.TextField(blank=True)),
            ],
        ),
        migrations.AddField(
            model_name='produto',
            name='categoria',
            field=models.ForeignKey(null=True, blank=True, on_delete=models.CASCADE, to='loja.categoria'),
        ),
        migrations.RunPython(create_categories_and_assign),
    ]
