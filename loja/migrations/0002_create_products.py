from django.db import migrations


def create_products(apps, schema_editor):
    Produto = apps.get_model('loja', 'Produto')
    Produto.objects.create(
        nome='Super Console X',
        descricao='Console de última geração com 1TB de armazenamento.',
        preco='1999.90',
        disponivel=True,
    )
    Produto.objects.create(
        nome='Joystick Pro',
        descricao='Controle sem fio com resposta rápida.',
        preco='249.50',
        disponivel=True,
    )
    Produto.objects.create(
        nome='Fone Gamer',
        descricao='Fone com microfone e som surround.',
        preco='399.99',
        disponivel=False,
    )
    Produto.objects.create(
        nome='Cabo HDMI 2m',
        descricao='Cabo HDMI 2.1 para transmissões em 4K.',
        preco='39.90',
        disponivel=True,
    )


class Migration(migrations.Migration):

    dependencies = [
        ('loja', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(create_products),
    ]
